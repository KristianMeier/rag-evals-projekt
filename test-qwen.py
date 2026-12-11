"""Samme spørgsmål og værktøj til qwen3.8 (Ollama) og llama-3.3 (vLLM). Kør: uv run python test_qwen.py"""
import os
import time

from openai import OpenAI

from chatbot_backend.tilstande import TILSTANDE

MODELLER = {
    "qwen3.8": ("https://srvllm.dst.local/ollama/v1", "qwen3.8:27b-mtp-bf16"),
    "llama-3.3": ("https://srvllm.dst.local/v1", "llama-3.3-70b"),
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

for navn, (url, model) in MODELLER.items():
    klient = OpenAI(base_url=url, api_key=os.environ["SRVLLM_API_KEY"], timeout=600)
    start = time.time()
    svar = klient.chat.completions.create(model=model, messages=beskeder, tools=VAERKTOEJ, temperature=0.1)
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