from langchain_mcp_adapters.client import MultiServerMCPClient # We will connect to Multiple servers.
from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import ToolMessage
import asyncio
import json, os

load_dotenv()

SERVERS = {
    "ExpenseTracker": {
      "command": "C:/Users/Anurag/miniconda3/envs/mcp-env/Scripts/uv.exe",
      "args": [
        "run",
        "--with",
        "fastmcp",
        "fastmcp",
        "run",
        "D:/AI/GenAI/GenAI_code/mcp-campusX/expense-tracker/main.py"
      ],
      "transport": "stdio",
      "env": {}
    }
,
    # "expense": {
    #     "transport": "streamable_http",  # if this fails, try "sse"
    #     "url": "https://splendid-gold-dingo.fastmcp.app/mcp"
    # },
    # "manim-server": {
    #     "transport": "stdio",
    #     "command": "/Library/Frameworks/Python.framework/Versions/3.11/bin/python3",
    #     "args": [
    #     "/Users/nitish/desktop/manim-mcp-server/src/manim_server.py"
    #   ],
    #     "env": {
    #     "MANIM_EXECUTABLE": "/Library/Frameworks/Python.framework/Versions/3.11/bin/manim"
    #   }
    # }
}

async def main():
    print("Starting...")
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()

    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool

    print("Available tools:", named_tools.keys())

    # Binding tools
    # llm = ChatOpenAI(model="gpt-5")
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.environ.get("GOOGLE_API_KEY"),
        # temperature=config.LLM_TEMPERATURE
    )
    llm_with_tools = llm.bind_tools(tools)

    # prompt = "Draw a triangle rotating in place using the manim tool."
    prompt = "What is my total expense from 20 Nov 2025 to 7 December 2025?"
    response = await llm_with_tools.ainvoke(prompt)

    # This handles the prompts which do not need a tool
    if not getattr(response, "tool_calls", None): # get attr tool_calls from response obj. return None if tool_call not found.
        print("\nLLM Reply:", response.content)
        return

    # This will run multiple tools if neccessary.
    tool_messages = []
    for tc in response.tool_calls:
        selected_tool = tc["name"]
        selected_tool_args = tc.get("args") or {}
        selected_tool_id = tc["id"]

        result = await named_tools[selected_tool].ainvoke(selected_tool_args) # Invoking the tool
        tool_messages.append(ToolMessage(tool_call_id=selected_tool_id, content=json.dumps(result)))
        

    final_response = await llm_with_tools.ainvoke([prompt, response, *tool_messages])
    print(f"Final response: {final_response.content}")


if __name__ == '__main__':
    asyncio.run(main())
