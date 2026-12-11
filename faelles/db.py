"""Forbindelse til den lokale Postgres (pgvector) i Docker. Bruges af søgningen, indlæsningerne og loggen."""

import os

import psycopg2

from faelles.konfiguration import hemmeligheder

DB_HOST = os.environ.get("PG_HOST", "localhost")  # "db" i docker compose
DB_NAVN = "rag"


def forbind():
    """Ny forbindelse. Husk at lukke den (brug try/finally eller with-blok på cursoren)."""
    return psycopg2.connect(
        host=DB_HOST, dbname=DB_NAVN, user=hemmeligheder.PG_BRUGER, password=hemmeligheder.PG_KODE
    )
