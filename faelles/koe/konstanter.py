"""Det, der er ens for RabbitMQ og Service Bus."""

KOEER = {"online-eval": "svar.givet"}  # kø -> emne (event), den modtager
MAKS_FORSOEG = 5  # derefter flyttes beskeden til dead-letter-køen


def pause(forsoeg):
    """Exponential backoff: 2, 4, 8, 16 sek. ... højst 30. Giver en overbelastet tjeneste (fx 429) tid til at komme sig."""
    return min(2 ** forsoeg, 30)
