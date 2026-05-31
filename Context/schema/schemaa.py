from pydantic import BaseModel
from dataclasses import dataclass
@dataclass
# class Data(BaseModel)
class Data:
    name:str
    age:int
    food:str

class Tool_schema(BaseModel):
    age:int 