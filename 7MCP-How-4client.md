# How to build MCP Clients
Code: https://github.com/campusx-official/mcp-client

Quick Revision: https://docs.google.com/document/d/1I26xHGosv0B7zgDl0sM_GZtlX20rPWYBPZHEcoREN7A/edit?usp=sharing

Learn LangGraph: https://www.youtube.com/playlist?list=PLKnIA16_RmvYsvB8qkUQuJmJNuiCUJFPL

Config Part: https://youtu.be/y-uPv3ltOTY?t=915&si=ObvzsrnWJZjDkG33

Async/Await Tutorial: https://realpython.com/async-io-python/

# Contents

1. [Intro](#intro)
2. [Getting Started](#getting-started)
3. [Creating Client](#creating-client)
    1. [Adding Stramlit UI to client](#adding-stramlit-ui-to-client)

# Intro

Client can be crate by:
- Official MCP Librariies
- FastMCP
![alt text](readme-img/image-215.png)
- Langchain MCP Adapters
![alt text](readme-img/image-216.png)

![alt text](readme-img/image-217.png)<br>
We will create a chatbot(client) connected to MCP servers *Maths-server(add, subs, divide,...)*, * Expense-Tracker*

![alt text](readme-img/image-218.png)

# Getting Started

![alt text](readme-img/image-219.png)

Create servers.


# Creating Client

*(You should know Async-await of Python.)*

![alt text](readme-img/image-220.png)<br>
Skeleton code. We will add to this code.(refer:` client1.py`)

Add Servers. Her adding only one server.<br>
```python
SERVERS = {
    "math": {
        "transport": "stdio",
        "command": "/Library/Frameworks/Python.framework/Versions/3.11/bin/uv",
        "args": [
            "run",
            "fastmcp",
            "run",
            "/Users/nitish/Desktop/mcp-math-server/main.py"
       ]
    },
    "expense": {
        "transport": "streamable_http",  # if this fails, try "sse"
        "url": "https://splendid-gold-dingo.fastmcp.app/mcp"
    }
}
```

Create client object. Run. This is a basic client.
```python
async def main():
    
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()

    print("tools: ", tools)

if __name__ == '__main__':
    asyncio.run(main())
```

![alt text](readme-img/image-221.png)<br>
You can see list of tools in console.

We will use an LLM and bind tools to them.
```python
# Binding tools
    llm = ChatOpenAI(model="gpt-5")
    llm_with_tools = llm.bind_tools(tools)
    prompt = "Draw a triangle rotating in place using the manim tool."
    response = await llm_with_tools.ainvoke(prompt)
```

## Adding Stramlit UI to client

Basic code is same.<br>
Refer: *client2.py*

![alt text](readme-img/image-222.png)

![alt text](readme-img/image-223.png)
