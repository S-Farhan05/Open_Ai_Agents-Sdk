from pydantic import BaseModel
from agents import RunContextWrapper

class Type(BaseModel):
   advice:str


async def data(ctx:RunContextWrapper,data:Type):
   print( f"{ctx.context}")
#    print(data) full get reason = 2+5 etc
   print(data.advice)


async def validate(ctx:RunContextWrapper ,agent):
   if ctx.context["age"] > 10:
      return True
   else:
      return False