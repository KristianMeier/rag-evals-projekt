"""Variant 4: samme agent med Microsoft Agent Framework (efterfølgeren til Semantic Kernel og AutoGen).

Byggeklodserne er en chat-klient (her Anthropic), en agent med instruktioner og værktøjer, og middleware: kode, der
kører omkring hvert værktøjskald, som filters i Semantic Kernel. Løkken kører klienten selv, og grænsen for
værktøjskald står i klientens function_invocation_configuration.

    docker compose exec app python -m agent_varianter.ms_agent_framework_agent "Min skærm er sort"
"""

import time

from agent_framework import Agent, FunctionInvocationContext, MCPStreamableHTTPTool
from agent_framework.anthropic import AnthropicClient

from agent_varianter.faelles import (MAKS_TOKENS, MAKS_VAERKTOEJSKALD, MCP_URL, MODEL, SYSTEMPROMPT, VAERKTOEJER,
                                     AgentSvar, Kildenumre, Vaerktoejskald, anthropic_noegle, kilder_i,
                                     koer_fra_kommandolinje, mcp_headers, ny_trace_id)

klient = AnthropicClient(
    api_key=anthropic_noegle(), model=MODEL,
    # Højst 5 værktøjskald. Når grænsen er nået, skal modellen svare med tekst (som i min egen løkke)
    function_invocation_configuration={"max_function_calls": MAKS_VAERKTOEJSKALD},
)
agent = Agent(client=klient, instructions=SYSTEMPROMPT,
              default_options={"max_tokens": MAKS_TOKENS})  # temperatur ignoreres for Anthropic


def tekst_af(resultat):
    """Værktøjets resultat som tekst (en tekst eller en liste af indholdsdele)."""
    if isinstance(resultat, list):
        return "\n".join(getattr(d, "text", None) or str(d) for d in resultat)
    return str(resultat)


async def svar(spoergsmaal: str, trace_id: str | None = None) -> AgentSvar:
    start = time.perf_counter()
    kald, nummerer = [], Kildenumre()

    async def omkring_kald(context: FunctionInvocationContext, call_next):
        """Function middleware: kører omkring hvert værktøjskald."""
        if context.function.name not in VAERKTOEJER:  # sidste sikring, som hooken i Agent SDK
            context.result = "Kun de to søgeværktøjer er tilladt."
            return                                     # call_next kaldes ikke, så værktøjet køres aldrig
        await call_next()                              # her køres værktøjet på MCP-serveren
        context.result = nummerer(tekst_af(context.result))  # fortløbende kildenumre, før modellen ser det
        kald.append(Vaerktoejskald(navn=context.function.name, argumenter=dict(context.arguments),
                                   resultat=context.result))

    # MCP-serveren kobles direkte på. allowed_tools viser kun de to værktøjer til modellen
    async with MCPStreamableHTTPTool(name="rag", url=MCP_URL, static_headers=mcp_headers(trace_id or ny_trace_id()),
                                     allowed_tools=VAERKTOEJER,
                                     # Tekstresultatet, ikke JSON-udgaven {"result": ...} (standard), så modellen
                                     # får det samme som i de andre varianter
                                     tool_result_content="content_only") as mcp:
        resultat = await agent.run(spoergsmaal, tools=mcp, middleware=[omkring_kald])

    brug = resultat.usage_details or {}
    return AgentSvar(svar=resultat.text, kilder=kilder_i(kald), vaerktoejskald=len(kald),
                     tokens_ind=brug.get("input_token_count") or 0, tokens_ud=brug.get("output_token_count") or 0,
                     sekunder=round(time.perf_counter() - start, 1), kald=kald)


if __name__ == "__main__":
    koer_fra_kommandolinje(svar)
