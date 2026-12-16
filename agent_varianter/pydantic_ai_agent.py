"""Variant 2: samme agent med Pydantic AI.

Pydantic AI kører selv løkken (model -> værktøjskald -> model ...). Man beskriver agenten: model, prompt, værktøjer og
hvilken type svaret skal have. Svaret valideres som en Pydantic-type. Er det ugyldigt, får modellen fejlen at vide og
prøver igen ("retry"), uden at vi selv skriver koden til det.

    docker compose exec app python -m agent_varianter.pydantic_ai_agent "Min skærm er sort"
"""

import re
import time

from pydantic import BaseModel, Field
from pydantic_ai import Agent, ModelRetry, RunContext, UsageLimits
from pydantic_ai.mcp import MCPToolset
from pydantic_ai.messages import ToolCallPart, ToolReturnPart
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.providers.anthropic import AnthropicProvider

from agent_varianter.faelles import (MAKS_TOKENS, MAKS_VAERKTOEJSKALD, MCP_URL, MODEL, SYSTEMPROMPT, VAERKTOEJER,
                                     AgentSvar, Kildenumre, Vaerktoejskald, anthropic_noegle, kilder_i, koer_fra_kommandolinje,
                                     mcp_headers, ny_trace_id)


class ModelSvar(BaseModel):
    """Det, modellen selv skal levere. Resten af AgentSvar (tokens, tid ...) måler vi."""
    svar: str = Field(min_length=20, description="Svaret til brugeren med kildehenvisninger som [1]")


agent = Agent(
    AnthropicModel(MODEL, provider=AnthropicProvider(api_key=anthropic_noegle())),
    output_type=ModelSvar,                       # svaret valideres som denne type
    instructions=SYSTEMPROMPT,
    model_settings={"max_tokens": MAKS_TOKENS},  # ingen temperatur: Haiku 5.5 understøtter den ikke
    retries={"output": 2},                       # højst 2 nye forsøg, hvis svaret er ugyldigt
)


@agent.output_validator
def tjek_henvisninger(ctx: RunContext, output: ModelSvar) -> ModelSvar:
    """Egen regel oven på typen: har agenten søgt, skal svaret henvise til kilderne."""
    har_soegt = any(isinstance(p, ToolReturnPart) and p.tool_name in VAERKTOEJER for m in ctx.messages for p in m.parts)
    if har_soegt and not re.search(r"\[\d+\]", output.svar):
        raise ModelRetry("Henvis til kilderne inde i teksten med deres nummer, fx [1].")  # modellen prøver igen
    return output


async def svar(spoergsmaal: str, trace_id: str | None = None) -> AgentSvar:
    start = time.perf_counter()
    nummerer = Kildenumre()

    async def efter_kald(ctx, kald_vaerktoej, navn, argumenter):
        """Kører omkring hvert værktøjskald: giver kilderne fortløbende numre, før modellen ser resultatet."""
        return nummerer(str(await kald_vaerktoej(navn, argumenter)))

    # MCP-serveren kobles direkte på. filtered() viser kun de to værktøjer til modellen
    mcp = MCPToolset(MCP_URL, headers=mcp_headers(trace_id or ny_trace_id()), process_tool_call=efter_kald)
    vaerktoejer = mcp.filtered(lambda ctx, v: v.name in VAERKTOEJER)

    resultat = await agent.run(spoergsmaal, toolsets=[vaerktoejer],
                               usage_limits=UsageLimits(tool_calls_limit=MAKS_VAERKTOEJSKALD))

    # Værktøjskaldene står i beskedhistorikken: et kald (ToolCallPart) og et resultat (ToolReturnPart) med samme id
    dele = [p for m in resultat.all_messages() for p in m.parts]
    resultater = {p.tool_call_id: p.model_response_str() for p in dele if isinstance(p, ToolReturnPart)}
    kald = [Vaerktoejskald(navn=p.tool_name, argumenter=p.args_as_dict(), resultat=resultater.get(p.tool_call_id, ""))
            for p in dele if isinstance(p, ToolCallPart) and p.tool_name in VAERKTOEJER]
    brug = resultat.usage
    return AgentSvar(svar=resultat.output.svar, kilder=kilder_i(kald), vaerktoejskald=len(kald),
                     tokens_ind=brug.input_tokens, tokens_ud=brug.output_tokens,
                     sekunder=round(time.perf_counter() - start, 1), kald=kald)


if __name__ == "__main__":
    koer_fra_kommandolinje(svar)
