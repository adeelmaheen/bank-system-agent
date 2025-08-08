from agents import Agent, Runner, input_guardrail, RunContextWrapper, TResponseInputItem, GuardrailFunctionOutput
from pydantic import BaseModel, Field
from typing import Any, List
from agents import InputGuardrailTripwireTriggered

# =========================================================================================




# Class for Guardrail Input  Response
class Check_Slang_Class(BaseModel):
    is_slang: bool = Field(..., description="Indicates if the input text contains slang or informal language, abusive language, or profanity return True.")
    reason: str = Field(..., description="Reason for the classification, e.g., 'contains slang or informal language' or 'does not contain slang or informal language'.")

# ===============================================================================================
# For Input Guardrail Agent
i_guardrail_agent = Agent(
    name = "input-guardrail-agent",
    instructions = """
    Always checks the input text contains slang or informal, abusive language.
    You will be given a text and you will need to determine if it contains slang or informal language.
    """,
    model = "gpt-4.1-mini",
    output_type = Check_Slang_Class
)

# =========================================================================================

# Input Guardrails
@input_guardrail
async def check_slang(ctx: RunContextWrapper, agent: Agent, input: str | list[TResponseInputItem]) -> GuardrailFunctionOutput:
    result = await Runner.run(i_guardrail_agent,input, context=ctx) 

    return GuardrailFunctionOutput(
        output_info = result.final_output,
        tripwire_triggered = result.final_output.is_slang
    )

# =========================================================================================
