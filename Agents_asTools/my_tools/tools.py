from agents import function_tool
@function_tool
def plus(n1:int ,n2:int):
    """Simple addition tool
    args
    n1:int
    n2:int
    """
    print("Plus function fire -->\n")
    return(n1+n2)

@function_tool
def multiply(n1:int ,n2:int):
    """Simple addition tool
    args
    n1:int
    n2:int
    """
    print("multiply function fire -->\n")
    return(n1*n2)

@function_tool
def divide(n1:int ,n2:int):
    """Simple divide tool
    if num 2 = 0 Say its an undefined error
    args
    n1:int
    n2:int
    """
    print("divide function fire -->\n")
    return(n1/n2)