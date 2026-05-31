from agents import RunContextWrapper ,Runner ,GuardrailFunctionOutput ,input_guardrail
from my_agents.guardrail import Guardrail_agent
from agents import Agent ,TResponseInputItem


@input_guardrail
async def guard(ctx:RunContextWrapper[None] ,agent:Agent,input :str | list[TResponseInputItem]) ->GuardrailFunctionOutput:

    result =await Runner.run(Guardrail_agent,input ,context=ctx.context)
    print(agent.name)
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered= not result.final_output.query_about_civil_engineering
    )