from typing import Any
from agents import Agent, RunHooks ,RunContextWrapper, Tool 


class Hooks(RunHooks):

    async def on_agent_start(self, context: RunContextWrapper, agent: Agent) -> None:
            print("Run hook agent")
            print("Agent run hook ->",agent.name)

    async def on_agent_end(
        self,
        context: RunContextWrapper,
        agent: Agent,
        output: Any,
    ) -> None:
        """Called when the agent produces a final output."""
        print("Run hook agent end")
        print("Agent end hook ->",agent.name)


    async def on_handoff(
         self,
        context: RunContextWrapper,
        from_agent: Agent,
        to_agent: Agent,
    ) -> None:
        """Called when a handoff occurs."""
        print("Handoff from ",from_agent.name)
        print("Handoff to ",to_agent.name)

    async def on_tool_start(
        self,
        context: RunContextWrapper,
        agent: Agent,
        tool: Tool,
    ) -> None:
        """Called concurrently with tool invocation."""
        print("Tool runner start")

    async def on_tool_end(
        self,
        context: RunContextWrapper,
        agent: Agent,
        tool: Tool,
        result: str,
    ) -> None:
        """Called after a tool is invoked."""
        print("Tool runner end")
       
  