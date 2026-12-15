"""Sender loggen til Application Insights med OpenTelemetry. Bruges, når settings.py har "monitorering": "azure".

Den lokale log i databasen kører videre, for siden og evals læser fra den. Det samme sendes desuden til Azure som
ét trace pr. spørgsmål:

    spørgsmål (rod)                       chatbot-backenden
      ├─ modelkald 1   tokens og pris
      ├─ værktøjskald  soeg_helpdesk_sager
      ├─ søgning       træf, søgemetode og tider   MCP-serveren (en anden proces)
      └─ modelkald 2

Backenden og MCP-serveren er to processer, og loggen skrives først, når et trin er færdigt. Derfor regnes OpenTelemetrys
trace-id og rodens span-id ud fra vores eget trace-id (fx "a1b2c3d4e5"). Så havner alle trin under samme spørgsmål,
uden at id'et skal sendes med mellem processerne. Vores id står også på hvert trin som rag.trace_id.

Login: Application Insights tager kun imod data fra et login med rollen "Monitoring Metrics Publisher" (nøgle-login er
slået fra). Connection string siger kun, hvor data skal hen, og står i .env som APPLICATIONINSIGHTS_CONNECTION_STRING.
"""

import contextvars
import hashlib
import os
import random
import sys
import time

from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.trace.id_generator import IdGenerator
from opentelemetry.trace import NonRecordingSpan, SpanContext, SpanKind, Status, StatusCode, TraceFlags, set_span_in_context

_tvunget = contextvars.ContextVar("tvunget_id", default=None)  # (trace-id, span-id) til den næste span


class _Id(IdGenerator):
    """Tilfældige id'er, undtagen når roden skal have det id, der er regnet ud fra vores trace-id."""

    def generate_trace_id(self):
        return (_tvunget.get() or (random.getrandbits(128),))[0]

    def generate_span_id(self):
        tvunget = _tvunget.get()
        return tvunget[1] if tvunget else random.getrandbits(64)


def _id(tekst, bits):
    return int(hashlib.sha256(tekst.encode()).hexdigest(), 16) >> (256 - bits) or 1


def _proces():
    """Fx chatbot_backend.server. Vises i Application Insights som "cloud role name"."""
    spec = getattr(sys.modules.get("__main__"), "__spec__", None)
    return spec.name if spec else "rag-projekt"


_forbindelse = os.environ.get("APPLICATIONINSIGHTS_CONNECTION_STRING")
if not _forbindelse:
    raise SystemExit("APPLICATIONINSIGHTS_CONNECTION_STRING mangler i .env (settings.py har \"monitorering\": \"azure\"). "
                     "Den står på Overview i Application Insights.")

from azure.identity import DefaultAzureCredential  # noqa: E402
from azure.monitor.opentelemetry.exporter import AzureMonitorTraceExporter  # noqa: E402

_udbyder = TracerProvider(resource=Resource.create({"service.name": _proces()}), id_generator=_Id())
# Spans sendes samlet i baggrunden, så et svar aldrig venter på Azure. Resten sendes, når processen stopper
_udbyder.add_span_processor(BatchSpanProcessor(
    AzureMonitorTraceExporter(connection_string=_forbindelse, credential=DefaultAzureCredential(process_timeout=60))))
_tracer = _udbyder.get_tracer("rag-projekt")

_spoergsmaal = {}  # trace-id -> oplysningerne fra start_trace, til roden laves i afslut_trace


def _ns(ms):
    """(start, slut) i nanosekunder for et trin, der lige er slut og varede ms millisekunder."""
    slut = time.time_ns()
    return slut - int((ms or 0) * 1_000_000), slut


def _under_rod(trace_id):
    if not trace_id:
        return None
    rod = SpanContext(_id(trace_id, 128), _id(trace_id + ":rod", 64), is_remote=True,
                      trace_flags=TraceFlags(TraceFlags.SAMPLED))
    return set_span_in_context(NonRecordingSpan(rod))


def _span(navn, trace_id, ms, attributter, kind=SpanKind.INTERNAL, fejl=None, rod=False):
    start, slut = _ns(ms)
    token = _tvunget.set((_id(trace_id, 128), _id(trace_id + ":rod", 64))) if rod else None
    try:
        span = _tracer.start_span(navn, context=None if rod else _under_rod(trace_id), kind=kind, start_time=start,
                                  attributes={k: v for k, v in {"rag.trace_id": trace_id, **attributter}.items()
                                              if v is not None})
    finally:
        if token:
            _tvunget.reset(token)
    if fejl:
        span.set_status(Status(StatusCode.ERROR, str(fejl)[:500]))
    span.end(end_time=slut)


def start_trace(trace_id, **oplysninger):
    _spoergsmaal[trace_id] = oplysninger


def afslut_trace(trace_id, status, ms_ialt, tokens_ind, tokens_ud, pris_usd, antal_modelkald, antal_vaerktoejskald,
                 fejl=None):
    o = _spoergsmaal.pop(trace_id, {})
    _span("spørgsmål", trace_id, ms_ialt, {
        "rag.spoergsmaal": o.get("spoergsmaal"), "rag.tilstand": o.get("tilstand"), "rag.status": status,
        "gen_ai.request.model": o.get("chat_model"), "gen_ai.request.temperature": o.get("temperatur"),
        "rag.prompt_hash": o.get("prompt_hash"), "rag.soegemetode": o.get("soegemetode"), "rag.reranker": o.get("reranker"),
        "gen_ai.usage.input_tokens": tokens_ind, "gen_ai.usage.output_tokens": tokens_ud, "rag.pris_usd": pris_usd,
        "rag.antal_modelkald": antal_modelkald, "rag.antal_vaerktoejskald": antal_vaerktoejskald,
        "rag.eval_koersel_id": o.get("eval_koersel_id"), "rag.testcase_id": o.get("testcase_id"),
    }, kind=SpanKind.SERVER, fejl=fejl, rod=True)  # SERVER: vises som en "request" i Application Insights


def modelkald(trace_id, nr, ms, model, finish_reason, tokens_ind, tokens_ud, tokens_taenkning, pris_usd):
    _span(f"modelkald {nr}", trace_id, ms, {
        "gen_ai.operation.name": "chat",
        "gen_ai.request.model": model or _spoergsmaal.get(trace_id, {}).get("chat_model"),
        "gen_ai.response.finish_reasons": finish_reason,
        "gen_ai.usage.input_tokens": tokens_ind, "gen_ai.usage.output_tokens": tokens_ud,
        "rag.tokens_taenkning": tokens_taenkning, "rag.pris_usd": pris_usd,
    }, kind=SpanKind.CLIENT)  # CLIENT: et kald ud af appen, vises som en "dependency"


def vaerktoejskald(trace_id, nr, ms, vaerktoej, tilladt, dublet):
    _span(f"værktøjskald {vaerktoej}", trace_id, ms, {"rag.vaerktoej": vaerktoej, "rag.tilladt": tilladt,
                                                       "rag.dublet": dublet, "rag.nr": nr})


def soegning(trace_id, vaerktoej, soegetekst, antal, ms_ialt, maalinger, traef, fejl, soegemetode, reranker):
    _span(f"søgning {vaerktoej}", trace_id, ms_ialt, {
        "rag.soegetekst": soegetekst, "rag.antal": antal, "rag.soegemetode": soegemetode, "rag.reranker": reranker,
        "rag.ms_embed": maalinger.get("ms_embed"), "rag.ms_db": maalinger.get("ms_db"),
        "rag.ms_rerank": maalinger.get("ms_rerank"), "rag.rerank_pris_usd": maalinger.get("rerank_pris_usd"),
        "rag.kilder": [t["kilde"] for t in (traef or [])[:antal]] or None,
    }, fejl=fejl)
