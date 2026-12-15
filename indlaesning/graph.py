"""Henter filer fra OneDrive med Microsoft Graph. Bruges, når settings.py har "dokumenter": "azure".

Log ind (første gang, og hvis loginnet udløber):  docker compose run --rm app python -m indlaesning.graph

Delegeret adgang: appen handler som dig og har kun rettigheden Files.Read. Den kan altså ikke ændre eller slette noget.
Appen har ingen hemmelighed (public client). Dit login gemmes i samme mappe som Azure-loginnet, uden for projektet og git.
"""

import os
import time
from pathlib import Path
from urllib.parse import quote

import httpx
import msal

GRAPH = "https://graph.microsoft.com/v1.0"
LOGIN = "https://login.microsoftonline.com/consumers"  # consumers = private Microsoft-konti
RETTIGHEDER = ["Files.Read"]
MAPPE = "rag-projekt"  # mappen i OneDrive, hvor filerne ligger
LOGIN_FIL = Path(os.environ.get("AZURE_CONFIG_DIR", "/azure")) / "graph_login.json"
FORSOEG = 5


class Graph:
    def __init__(self):
        klient_id = os.environ.get("GRAPH_CLIENT_ID")
        if not klient_id:
            raise SystemExit("GRAPH_CLIENT_ID mangler i .env. Det er Application (client) ID fra din app-registrering.")
        self.cache = msal.SerializableTokenCache()
        if LOGIN_FIL.exists():
            self.cache.deserialize(LOGIN_FIL.read_text(encoding="utf-8"))
        self.app = msal.PublicClientApplication(klient_id, authority=LOGIN, token_cache=self.cache)
        self.http = httpx.Client(timeout=60, follow_redirects=True)

    def _gem_login(self):
        if self.cache.has_state_changed:
            LOGIN_FIL.parent.mkdir(parents=True, exist_ok=True)
            LOGIN_FIL.write_text(self.cache.serialize(), encoding="utf-8")

    def log_ind(self):
        """Device code flow: du skriver en kode i din browser, og appen får et token. Den ser aldrig din adgangskode."""
        flow = self.app.initiate_device_flow(scopes=RETTIGHEDER)
        if "user_code" not in flow:
            raise SystemExit(f"Kunne ikke starte login: {flow.get('error_description', flow)}")
        print(flow["message"], flush=True)
        svar = self.app.acquire_token_by_device_flow(flow)
        if "access_token" not in svar:
            raise SystemExit(f"Login mislykkedes: {svar.get('error_description', svar.get('error'))}")
        self._gem_login()

    def _token(self):
        """Et gyldigt token. msal fornyer det selv, når det er udløbet (efter ca. en time)."""
        konti = self.app.get_accounts()
        svar = self.app.acquire_token_silent(RETTIGHEDER, account=konti[0]) if konti else None
        if not svar or "access_token" not in svar:
            raise SystemExit("Ikke logget ind i OneDrive. Kør: docker compose run --rm app python -m indlaesning.graph")
        self._gem_login()
        return svar["access_token"]

    def _hent(self, url):
        for forsoeg in range(1, FORSOEG + 1):
            # Filens indhold hentes via en omstilling til en anden server. httpx sender ikke tokenet med dertil
            svar = self.http.get(url, headers={"Authorization": f"Bearer {self._token()}"})
            if svar.status_code not in (429, 500, 502, 503, 504) or forsoeg == FORSOEG:
                svar.raise_for_status()
                return svar
            time.sleep(min(int(svar.headers.get("Retry-After", 2 ** forsoeg)), 60))

    def filer(self, undermappe):
        """Alle filer i MAPPE/undermappe og dens undermapper: (sti i forhold til undermappen, filens oplysninger)."""
        def gennemgaa(url, sti):
            while url:
                side = self._hent(url).json()
                for ting in side["value"]:
                    if "folder" in ting:
                        yield from gennemgaa(f"{GRAPH}/me/drive/items/{ting['id']}/children", f"{sti}{ting['name']}/")
                    elif "file" in ting:
                        yield f"{sti}{ting['name']}", ting
                url = side.get("@odata.nextLink")  # lange mapper kommer i flere sider

        try:
            yield from gennemgaa(f"{GRAPH}/me/drive/root:/{quote(f'{MAPPE}/{undermappe}')}:/children", "")
        except httpx.HTTPStatusError as fejl:
            if fejl.response.status_code != 404:
                raise
            raise SystemExit(f"Mappen {MAPPE}/{undermappe} findes ikke i OneDrive.") from None

    def indhold(self, fil_id):
        return self._hent(f"{GRAPH}/me/drive/items/{fil_id}/content").content

    def version(self, fil_id):
        """Nummeret på den nyeste version i OneDrives versionshistorik."""
        versioner = self._hent(f"{GRAPH}/me/drive/items/{fil_id}/versions").json()["value"]
        return max(versioner, key=lambda v: v["lastModifiedDateTime"])["id"]


if __name__ == "__main__":
    graph = Graph()
    graph.log_ind()
    print(f"Logget ind. {MAPPE}/help_desk/sager: {sum(1 for _ in graph.filer("help_desk/sager"))} fil(er)")  # iso er valgfri
