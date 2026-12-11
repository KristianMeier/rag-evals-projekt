"""Samme spørgsmål og værktøj til en eller flere modeller hos OpenRouter.

Kør fra projektmappen (nøglen kommer fra .env):
    docker compose run --rm app python test-openrouter.py
"""
import os
import time

import httpx
from openai import OpenAI

from chatbot_backend.tilstande import TILSTANDE

# (adresse, model, miljøvariabel med nøglen)
MODELLER = {
    "openrouter qwen4": ("https://openrouter.ai/api/v1", "qwen/qwen4-35b-a3b", "OPENROUTER_API_KEY"),
}
SPOERGSMAAL = "Må jeg bruge ChatGPT til fortrolige data?"
VAERKTOEJ = [{
    "type": "function",
    "function": {
        "name": "soeg_iso_procedurer",
        "description": "Finder de mest relevante afsnit i AI-ledelsessystemets ISO 42001-dokumenter. "
                       "Dokumenterne er på engelsk, så søg helst på engelsk.",
        "parameters": {
            "type": "object",
            "properties": {
                "spoergsmaal": {"type": "string", "description": "Søgeteksten"},
                "antal": {"type": "integer", "default": 5},
            },
            "required": ["spoergsmaal"],
        },
    },
}]
beskeder = [
    {"role": "system", "content": TILSTANDE["iso"]["prompt"]},
    {"role": "user", "content": SPOERGSMAAL},
]

http = httpx.Client(timeout=600)

for navn, (url, model, noegle) in MODELLER.items():
    if not os.environ.get(noegle):
        print(f"\n===== {navn}: springes over, {noegle} er ikke sat i sessionen")
        continue
    klient = OpenAI(base_url=url, api_key=os.environ[noegle], http_client=http)
    start = time.time()
    try:
        svar = klient.chat.completions.create(model=model, messages=beskeder, tools=VAERKTOEJ, temperature=0.1)
    except Exception as fejl:
        print(f"\n===== {navn} ({model}): FEJL efter {time.time() - start:.1f} sek.: {fejl!r}")
        continue
    besked = svar.choices[0].message
    print(f"\n===== {navn} ({model}): {time.time() - start:.1f} sek., "
          f"tokens ind/ud {svar.usage.prompt_tokens}/{svar.usage.completion_tokens}, "
          f"finish={svar.choices[0].finish_reason}")
    ekstra = besked.model_extra or {}
    taenkning = ekstra.get("reasoning") or ekstra.get("reasoning_content")
    if taenkning:
        print("Tænkning:", taenkning[:600])
    for kald in besked.tool_calls or []:
        print("Værktøjskald:", kald.function.name, kald.function.arguments)
    if besked.content:
        print("Tekst:", besked.content[:1000])
