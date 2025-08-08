from agents import Agent, Runner, output_guardrail, RunContextWrapper, GuardrailFunctionOutput
from pydantic import BaseModel, Field
from typing import Any
from agents import output_guardrail, OutputGuardrailTripwireTriggered

# Class for Guardrail Output Response
class Check_Response_Class(BaseModel):
    is_not_banking_related: bool = Field(..., description="Indicates if the LLM response is not related to banking sector, return True.")
    reason: str = Field(..., description="Reason for the classification, e.g., 'response is not related to banking sector' or 'response is related to banking sector'.")

# ================================================================================================
# For Output Guardrail Agent
o_guardrail_agent = Agent(
    name = "output-guardrail-agent",
    instructions = """
    LLM and you are only specialized for banking sector agent never answer any other question. which is not related to banking sector. say sorry im only specialized for banking sector.
    Always checks the LLM text response contains slang or informal, abusive language.
    determine if it contains slang or informal language.
    """,
    model = "gpt-4.1-mini",
    output_type = Check_Response_Class
)


# =========================================================================================
# Output Guardrail
@output_guardrail
async def response_check(ctx: RunContextWrapper, agent: Agent, output: Any) -> GuardrailFunctionOutput:

    result = await Runner.run(o_guardrail_agent, output, context=ctx)

    return GuardrailFunctionOutput(
        output_info = result.final_output,
        tripwire_triggered = result.final_output.is_not_banking_related
    )
