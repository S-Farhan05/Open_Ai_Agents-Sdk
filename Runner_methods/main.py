from agents import Runner , set_tracing_disabled
from my_agents.agents import Assistant
import asyncio
from openai.types.responses import ResponseTextDeltaEvent
set_tracing_disabled(True)

print("Welcome to agents : ")
# ques = input("Ask : ")



async def main():
    res = Runner.run_streamed(starting_agent=Assistant,input="Essay in 1000 words on ai")
    # print(res.final_output)


    # async for i in res.stream_events():
    #     if i.type == "raw_response_event" and isinstance(i.data,ResponseTextDeltaEvent):
    #      print(i.data.delta ,end="" ,flush=True)
        #  print(i.data) we have delta but other objs as well thats why error come in simple ask

    async for i in res.stream_events():
         if i.type == "run_item_stream_event":
             print(i)
         if i.item.type =="handoff_output_item":
             print(i.item.source_agent)



asyncio.run(main()) 





# async def main():
#     res = await Runner.run(starting_agent=Assistant,input=ques)
#     print(res.final_output)

# asyncio.run(main()) 


# res = Runner.run_sync(starting_agent=Assistant,input=ques)
# print(res.final_output)
