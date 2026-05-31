from typing import Any
from agents import Agent, AgentHooks ,RunContextWrapper, Tool 
import requests

class Hooks(AgentHooks):
       
    async def on_start(self, context: RunContextWrapper, agent: Agent) -> None:
        """Called before the agent is invoked. Called each time the running agent is changed to this
        agent."""

        
        print(f"Agent hook is {agent.name} running with context : {context.context}")
        url =f"https://jsonplaceholder.typicode.com/users/{context.context["id"]}"
        res = requests.get(url)
        result = res.json()
        context.context["obj"] = result
        

    async def on_end(self,context: RunContextWrapper,agent: Agent,output: Any,) -> None:
         """Called when the agent produces a final output."""

         print(f"End Agent hook  is {agent.name} and context updated to{context.context}")



    async def on_tool_start(
        self,
        context: RunContextWrapper,
        agent: Agent,
        tool: Tool,
    ) -> None:
        """Called concurrently with tool invocation."""
        print(f"Tool starting (Agent) :{tool.name}")
        print(f"Description (Agent): {tool.description}")
        

    async def on_tool_end(
        self,
        context: RunContextWrapper,
        agent: Agent,
        tool: Tool,
        result: str,
    ) -> None:
        """Called after a tool is invoked."""
        print("Tool ended (Agent hook)")


    # async def on_handoff(
    #     self,
    #     context: RunContextWrapper,
    #     agent: Agent,
    #     source: Agent,
    # ) -> None:
    #     """Called when the agent is being handed off to. The `source` is the agent that is handing
    #     off to this agent."""
    #     print("Handoff happens")   
       
        
           
