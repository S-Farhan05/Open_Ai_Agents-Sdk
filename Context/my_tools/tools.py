from agents import function_tool ,RunContextWrapper, FunctionTool
from schema.schemaa import  Tool_schema,Data

async def user(ctx:RunContextWrapper,arg):
    obj=Tool_schema.model_validate_json(arg)
    return f"The age of user is{obj.age}"

@function_tool
def get_food(ctx:RunContextWrapper[Data]):
    """Function which answer food name etc"""
    print("Function tool---> fired")
    # print(ctx)
    return f"ctx--->{ctx.context.food}"

def validate(ctx:RunContextWrapper[Data],tool:FunctionTool):
    if ctx.context.age > 10:
        return True
    else:
        return False

# dynamic instruction has ctx and agent //
# local lvl context has only context
# llm lvl function validates must passed a parameter for tool

get_age = FunctionTool(
    name="User_age",# cant have spaces
    description="Get the age of the user",
    params_json_schema=Tool_schema.model_json_schema(),
    on_invoke_tool=user,
    is_enabled=validate
    

)