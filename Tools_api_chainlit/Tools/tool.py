from agents import function_tool
from decouple import config
import requests

@function_tool
def Maths_tool(n1:int , n2:int) ->str:
    """
    Simple function to perform all basic arthimatic operations on 2 numbers , Gives ans with details also
    

    Args:
    n1:int
    n2:int
    """
    print("Function tool called")
    return f"{n1+n2}{n1*n2}{n1-n2}{n1/n2}"

Api_key = config("WEATHER_API_KEY")

@function_tool
def Weather(city:str)->str:
    response = requests.get(f"http://api.weatherapi.com/v1/current.json?key={Api_key}&q={city}")
    result = response.json()
    # print(result) (All That api send)
    return f"The current Weather in {city} is {result['current']['temp_c']}*C with{result['current']['condition']['text']}"
    


