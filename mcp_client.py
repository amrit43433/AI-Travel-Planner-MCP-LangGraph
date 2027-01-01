import os #to use in handling env
import asyncio #to working simultaneously with different task while data is been communicated in mcp

from  dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient #to create mcp client

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

client = MultiServerMCPClient(
    #mention the mcp server you want to use with this client
    #e.g tavily

    {
        "tavily":{                  #server name(given by us anything)
            "transport": "streamable_http",                #mode
            "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={TAVILY_API_KEY}"
        }
    }
)


'''tools discovery'''
# async def main():   #do this task side by side while other task is going on and not finishedyet

#     tools = await client.get_tools()

#     print("\nAvailable mcp tools are:\n")

#     for tool in tools:
#         print(tool.name)




# using MCP server and passing query to use tools
# async def main():   

#     tools = await client.get_tools()

#     search_tool = next(
#         tool
#         for tool in tools
#         if tool.name == "tavily_search"
#     )

#     result = await search_tool.ainvoke(
#         {
#             "query": "Best hotels in Delhi"
#         }
#     )


#     print(result)

"""------------------------------------------------------------------"""
search_tool=None

async def initialize_mcp():
    global search_tool
    if search_tool is not None:
        return

    tools = await client.get_tools()
    print("\nAvailable MCP Tools:")

    for tool in tools:
        print(tool.name)


    search_tool = next(
        tool
        for tool in tools
        if tool.name == "tavily_search"
    )

# function to work with main.py
async def tavily_mcp_search(query: str):
    await initialize_mcp()
    result = await search_tool.ainvoke(
        {
            "query": query
        }
    )
"""------------------------------------------------------------------"""



if __name__ == "__main__":
    asyncio.run(main())


