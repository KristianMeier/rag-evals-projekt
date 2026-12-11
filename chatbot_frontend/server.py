"""Chatbottens FRONTEND-server: sender kun siden (static/index.html) til browseren.

Den ved intet om sprogmodeller, MCP eller databasen. Når brugeren spørger, taler
siden direkte med backend-serveren på port 7865.

Start fra projektmappen:  uv run python -m chatbot_frontend.server   og åbn  http://localhost:7864
"""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from faelles.logning import logning

PORT = 7864
STATIC_MAPPE = Path(__file__).resolve().parent / "static"  # kun denne mappe kan hentes udefra

if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory=str(STATIC_MAPPE))
    logning(f"Chatbot-frontend startet på port {PORT}. Sender filer fra {STATIC_MAPPE}")
    ThreadingHTTPServer(("0.0.0.0", PORT), handler).serve_forever()
