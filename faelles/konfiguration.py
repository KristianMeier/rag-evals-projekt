"""Nøglerne til OpenRouter og MCP-serveren: fra .env eller fra Azure Key Vault.

settings.py bestemmer, hvor de kommer fra (BACKEND["secrets"]):
    "lokal"   miljøvariabler, som docker compose sætter fra .env
    "azure"   Azure Key Vault. Vaultens navn står i .env (AZURE_KEY_VAULT_NAVN); det er ikke hemmeligt

Al anden kode skriver bare hemmeligheder.MCP_TOKEN og ved ikke, hvor værdien kommer fra.
"""

import os

from settings import BACKEND

_hentet = {}  # navn -> værdi. Hver nøgle hentes kun én gang pr. proces


def _fra_miljoe(navn):
    if not os.environ.get(navn):
        raise SystemExit(f"Miljøvariablen {navn} mangler. Skriv den i .env, og start med docker compose (se README).")
    return os.environ[navn]


def _fra_key_vault(navn):
    """Henter nøglen fra vaulten. Der falder ALDRIG tilbage til .env ved fejl, for så ville man ikke opdage fejlen."""
    from azure.core.exceptions import ClientAuthenticationError, HttpResponseError, ResourceNotFoundError, ServiceRequestError
    from azure.identity import DefaultAzureCredential
    from azure.keyvault.secrets import SecretClient

    vault = _fra_miljoe("AZURE_KEY_VAULT_NAVN")
    secret = navn.replace("_", "-")  # Key Vault tillader ikke understreg i navne
    # DefaultAzureCredential prøver flere slags login efter tur. Her finder den "az login"; i Azure ville den finde
    # appens egen identitet (managed identity), uden at koden skulle ændres
    with DefaultAzureCredential(process_timeout=60) as login, \
            SecretClient(f"https://{vault}.vault.azure.net", login) as klient:
        try:
            return klient.get_secret(secret).value
        except ClientAuthenticationError:
            raise SystemExit("Ikke logget ind i Azure. Kør azure-login.cmd i projektmappen, og genstart appen") from None
        except ResourceNotFoundError:
            raise SystemExit(f"Key Vault '{vault}' har ingen secret med navnet {secret}.") from None
        except ServiceRequestError:
            raise SystemExit(f"Kan ikke nå Key Vault '{vault}'. Tjek AZURE_KEY_VAULT_NAVN i .env og netforbindelsen.") from None
        except HttpResponseError as fejl:
            if fejl.status_code != 403:
                raise
            raise SystemExit(f"Ingen adgang til {secret} i Key Vault '{vault}'. Dit login skal have rollen "
                             "'Key Vault Secrets User' (Access control (IAM) på vaulten).") from None


def hent(navn):
    if navn not in _hentet:
        _hentet[navn] = (_fra_key_vault if BACKEND["secrets"] == "azure" else _fra_miljoe)(navn)
    return _hentet[navn]


def kraev(*navne):
    """Stopper med en tydelig besked, hvis en af nøglerne mangler. Kaldes ved opstart."""
    for navn in navne:
        hent(navn)


class _Hemmeligheder:
    """hemmeligheder.OPENROUTER_API_KEY osv."""

    def __getattr__(self, navn):
        return hent(navn)


hemmeligheder = _Hemmeligheder()
