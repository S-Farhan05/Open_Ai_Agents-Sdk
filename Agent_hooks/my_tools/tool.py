from agents import function_tool

@function_tool
def plus(n1:int ,n2:int):
    """
    A function to add 2 number
    """
    print("Funtion plus fire -->")
    return f"The answer is {n1+n2}"