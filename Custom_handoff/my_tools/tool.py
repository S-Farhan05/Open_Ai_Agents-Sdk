from agents import function_tool

@function_tool
def plus(n1:int ,n2:int):
    """You are a addition tool for 2 numbers """
    print("Function plus fired--->")
    return f"{n1+n2}"

@function_tool
def youtube(name:str):
    """You display the name of youtuber"""
    print("Youtube func fire -->")
    return f"The name of youtuber is {name}"