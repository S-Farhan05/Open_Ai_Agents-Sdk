from agents import SQLiteSession ,Runner , set_tracing_disabled
from my_agents.agents import Assistant
import asyncio

set_tracing_disabled(True)

Session = SQLiteSession(session_id="Users",db_path="talks.db")

async def sql():
    item = await Session.get_items()
    # print(item)
    # await Session.clear_session()
    # await Session.pop_item()

    for user in item:
        print(f"Role: {user['role']}\n Content: {user['content']}\n\n")


#MULTIPLE IDS DEKHNA KESE SAVE KARO
# CHANINLIT KARNA . GPT KI TRAAH LINE BY LINE KESE DAI , ASYNC ALSO RUNNER KAI SAATH , TRACING IN OPEN AI AND TOOLS ETC CALLING


asyncio.run(sql())
# while True:
    
#     res = input("Enter Ur prompt : ")

#     if res.lower() == "exit":
#         break

#     ans=Runner.run_sync(starting_agent=Assistant,input=res,session=Session)
#     print(ans.final_output)