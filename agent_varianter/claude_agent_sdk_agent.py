"""Variant 3: samme agent med Claude Agent SDK.

Agent SDK er Claude Code som bibliotek: Python-pakken starter Claude Code-programmet (som følger med pakken, så der
skal ikke Node i imaget) og taler med det. Det har selv mange værktøjer (filer, shell, web), så det meste her handler
om at lukke ned, så kun mine to MCP-værktøjer er tilbage:
    tools=[]                 ingen indbyggede værktøjer
    setting_sources=[]       læser ikke CLAUDE.md og indstillinger fra disken
    strict_mcp_config=True   kun MCP-serveren herfra, ingen andre
    allowed_tools            godkender mine to værktøjer automatisk (det forbyder ikke andre, derfor resten)
    permission_mode dontAsk  alt, der ikke er godkendt, afvises uden at spørge
    PreToolUse-hook          afviser og logger alle andre værktøjskald, som sidste sikring

    docker compose exec app python -m agent_varianter.claude_agent_sdk_agent "Min skærm er sort"
"""

import json
import time

from claude_agent_sdk import ClaudeAgentOptions, HookMatcher, ResultMessage, query

from agent_varianter.faelles import (MAKS_VAERKTOEJSKALD, MCP_URL, MODEL, SYSTEMPROMPT, VAERKTOEJER, AgentSvar,
                                     Kildenumre, Vaerktoejskald, anthropic_noegle, kilder_i, koer_fra_kommandolinje,
                                     mcp_headers, ny_trace_id)
from faelles.logning import logning

TILLADTE = [f"mcp__rag__{navn}" for navn in VAERKTOEJER]  # SDK'en kalder MCP-værktøjer mcp__<server>__<værktøj>


def tekst_af(resultat):
    """MCP-resultatet som tekst. SDK'en giver det som JSON-tekst: {"result": "..."}"""
    return json.loads(resultat)["result"]


async def svar(spoergsmaal: str, trace_id: str | None = None) -> AgentSvar:
    start = time.perf_counter()
    kald, nummerer = [], Kildenumre()

    async def kun_mine_vaerktoejer(data, tool_use_id, context):
        """PreToolUse: kører før hvert værktøjskald. Alt andet end mine to værktøjer afvises og logges."""
        if data["tool_name"] in TILLADTE:
            return {}
        logning(f"Agent SDK: blokerede {data['tool_name']}")
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                       "permissionDecisionReason": "Kun de to søgeværktøjer er tilladt."}}

    async def efter_kald(data, tool_use_id, context):
        """PostToolUse: giver kilderne fortløbende numre, før modellen ser resultatet, og gemmer kaldet."""
        tekst = nummerer(tekst_af(data["tool_response"]))
        kald.append(Vaerktoejskald(navn=data["tool_name"].split("__")[-1], argumenter=data["tool_input"],
                                   resultat=tekst))
        return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                       "updatedMCPToolOutput": json.dumps({"result": tekst}, ensure_ascii=False)}}

    options = ClaudeAgentOptions(
        model=MODEL,
        system_prompt=SYSTEMPROMPT,       # en tekst erstatter Claude Codes egen systemprompt
        tools=[], setting_sources=[], strict_mcp_config=True,
        mcp_servers={"rag": {"type": "http", "url": MCP_URL, "headers": mcp_headers(trace_id or ny_trace_id())}},
        allowed_tools=TILLADTE,
        permission_mode="dontAsk",
        hooks={"PreToolUse": [HookMatcher(hooks=[kun_mine_vaerktoejer])],
               "PostToolUse": [HookMatcher(matcher="mcp__rag__.*", hooks=[efter_kald])]},
        max_turns=MAKS_VAERKTOEJSKALD + 1,  # en tur = ét modelsvar. Der er ingen grænse for selve værktøjskaldene
        cwd="/tmp",                         # en mappe uden projektets filer
        env={"ANTHROPIC_API_KEY": anthropic_noegle(), "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1"},
    )

    resultat = None
    async for besked in query(prompt=spoergsmaal, options=options):
        if isinstance(besked, ResultMessage):  # den sidste besked: svaret, forbrug og pris
            resultat = besked
    if resultat is None or resultat.is_error:
        raise RuntimeError(f"Agent SDK gav intet svar: {resultat and (resultat.subtype, resultat.errors)}")

    brug = resultat.usage or {}
    # Claude Code bruger prompt caching, så inputtet er delt i tre tal. Alle tre er tokens ind
    tokens_ind = sum(brug.get(n, 0) or 0 for n in ("input_tokens", "cache_creation_input_tokens",
                                                   "cache_read_input_tokens"))
    return AgentSvar(svar=resultat.result or "", kilder=kilder_i(kald), vaerktoejskald=len(kald),
                     tokens_ind=tokens_ind, tokens_ud=brug.get("output_tokens", 0) or 0,
                     sekunder=round(time.perf_counter() - start, 1), kald=kald)


if __name__ == "__main__":
    koer_fra_kommandolinje(svar)
