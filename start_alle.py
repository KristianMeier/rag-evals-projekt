"""Starter MCP-serveren og chatbot-backenden i samme container. Siden (Angular) kører i containeren web.

Start fra projektmappen:  docker compose up --build   (kører start_alle.py i containeren)
Stop begge med Ctrl+C.
"""

import subprocess
import sys
import time
from pathlib import Path

PROJEKTMAPPE = Path(__file__).resolve().parent
SERVERE = ["mcp_server.server", "chatbot_backend.server"]


def stop(processer):
    for p in processer.values():
        if p.poll() is None:
            p.terminate()
    for p in processer.values():
        try:
            p.wait(timeout=10)
        except subprocess.TimeoutExpired:
            p.kill()


if __name__ == "__main__":
    processer = {}
    for modul in SERVERE:
        processer[modul] = subprocess.Popen([sys.executable, "-m", modul], cwd=PROJEKTMAPPE)
        time.sleep(2)  # MCP-serveren skal være klar, før backenden får spørgsmål

    print("MCP-server og backend kører. Åbn http://localhost:7864  -  stop med Ctrl+C")
    try:
        while True:
            for modul, p in processer.items():
                if p.poll() is not None:
                    print(f"{modul} stoppede (kode {p.returncode}). Stopper de andre.")
                    stop(processer)
                    sys.exit(1)
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopper serverne ...")
        stop(processer)
