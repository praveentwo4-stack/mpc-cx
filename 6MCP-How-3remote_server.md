# Creating remote MCP server
[Youtube](readme-img/https://www.youtube.com/watch?v=GF7-ZzUausU&list=PPSV&t=50s),
[Github](readme-img/https://github.com/campusx-official/test-remote-mcp-server)

# Contents

1. [Intro](readme-img/#intro)
2. [Plan](readme-img/#plan)
3. [Steps to create](readme-img/#steps-to-create)
    1. [Make ExpenseTracker Remote MCP Server](readme-img/#make-expensetracker-remote-mcp-server)
    2. [Flaws in original Expense tracker code](readme-img/#flaws-in-original-expense-tracker-code)
        1. [It is syncronous](readme-img/#it-is-syncronous)
        2. [Not maintaining seperate User](readme-img/#not-maintaining-seperate-user)
    1. [For Pro Plan](readme-img/#for-pro-plan)
    2. [For Free Plan](readme-img/#for-free-plan)

# Intro

- Remote servers can cater mutiple clients.
- Can do more compute intensive tasks.
- Can be slow because they interact over a network.

# Plan

![alt text](readme-img/image-203.png)

# Steps to create

![alt text](readme-img/image-204.png)

Created *demo-remote-mcp* folder.

**The only differnce in code of remote MCP from local MCP:**
```python
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
```

**To run in production mode:**
`>uv run main.py`

![alt text](readme-img/image-205.png)

**To run in dev mode**<br>
`uv run fastmcp dev main.py`

Click on Streamable HTTP and Connect<br>
![alt text](readme-img/image-206.png)<br>
To check Goto Tools -> random numbers -> Give inputs and see outputs.

Goto https://fastmcp.cloud/

Goto Deploy from you own code -> connect the github repo.
<br>
![alt text](readme-img/image-207.png)

Entrypoint = main.py

![alt text](readme-img/image-208.png)
<br>
The Settings for demo.

[Goto Contents](readme-img/#contents)

## Make ExpenseTracker Remote MCP Server

![alt text](readme-img/image-211.png)<br>
Change these lines in code.

There was originally error. The DB was in read-only mode in the server. So campusX changed the code. It is creating a directory.<br>
[Changes Expense Tracker github code](readme-img/https://github.com/campusx-official/test-remote-mcp-server)

[Goto Contents](readme-img/#contents)

## Flaws in original Expense tracker code

### It is syncronous

If one user using add_expense() it is locked. Other users have to wait.

**Changes:**

```python
# Use aiosqlite. Async I/O
import aiosqlite

# Use async version of tools
@mcp.tool()
async def list_expenses(start_date, end_date):
    ...
```

[Goto Contents](readme-img/#contents)

### Not maintaining seperate User

Need of Authentication.<br>
All users can see other user's expenses.
<br>
*We will cover that in "Creating MCP CLient" lesson.*
# Using remote MCP in Claude Desktop

## For Pro Plan
Settings -> Connentors -> Add Custom Connector
<br>
![alt text](readme-img/image-209.png)

If you push code to existing repo you will see following:<br>
![alt text](readme-img/image-212.png)

![alt text](readme-img/image-210.png)
<br>
Server listed in Claude Desktop

[Goto Contents](readme-img/#contents)

## For Free Plan

An alternate to "Add Connector", Proxy server.

![alt text](readme-img/image-213.png)<br>
Put a Porxy server between Claude desktop and Remote MCP server.

Proxy server is a Local MCP server.
```python
## proxy.py
from fastmcp import FastMCP

# Create a proxy to your remote FastMCP Cloud server
# FastMCP Cloud uses Streamable HTTP (default), so just use the /mcp URL
mcp = FastMCP.as_proxy(
    "https://splendid-gold-dingo.fastmcp.app/mcp",  # Standard FastMCP Cloud URL
    name="My Server Proxy"
)

if __name__ == "__main__":
    # This runs via STDIO, which Claude Desktop can connect to
    mcp.run()
```

Run it is *dev* mode and check.<br>
There may be delay as connecting to remote. Check *tools*.<br>
![alt text](readme-img/image-214.png)

Run in prod mode and Install it in claude desktop.

[Goto Contents](readme-img/#contents)
