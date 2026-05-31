from agents import Runner ,output_guardrail ,GuardrailFunctionOutput ,RunContextWrapper 
from my_agents.guardrail import Guardrail_agent

@output_guardrail
async def DataOut(ctx:RunContextWrapper , agent ,input):
    result = await Runner.run(Guardrail_agent,input,context=ctx.context)

    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.Financial_situation_of_company 
    )
