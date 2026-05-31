from pydantic import BaseModel

class DataValidate(BaseModel):
    query_about_civil_engineering:bool
    Financial_situation_of_company :bool
    reason:str