# How to Local MCP Server

# Contents

1. [Plan of Action](readme-img/#plan-of-action)
2. [MCP and FastMCP](readme-img/#mcp-and-fastmcp)
3. [Creating a local Travel Expense Tracker](readme-img/#creating-a-local-travel-expense-tracker)
  1. [Basic Setup](readme-img/#basic-setup)
  2. [Creating the MCP server](readme-img/#creating-the-mcp-server)
    1. [Running in dev mode](readme-img/#running-in-dev-mode)
    2. [Running in prod mode](readme-img/#running-in-prod-mode)
  3. [Creating client](readme-img/#creating-client)
4. [Features of ExpenseTracker](readme-img/#features-of-expensetracker)
5. [FasetAPI and Fast MCP](readme-img/#fasetapi-and-fast-mcp)


# Plan of Action

![alt text](readme-img/image-179.png)<br>
Later we will deploy in a remote server.

# MCP and FastMCP

If we write our own code:
- It will be complex
- If we create more than one server, code is redundant.

We have pre-defined libraries we can use. 
There are two libraries/SDK:
- MCP
- FastMCP

![alt text](readme-img/image-180.png)
<br>
`pip install mcp[cli]` will install the mcp SDK.

![alt text](readme-img/image-181.png)
mcp SDK is code heavy. Lot of boiler-plate code.

![alt text](readme-img/image-182.png)
FastMCP is an abstraction of mcp SDK. Beginner friendly.
<br>
It became so famous that cmp SDK adopted it, *mcp.server.fastmcp*. (Like tensorflow and keras)

![alt text](readme-img/image-183.png)
<br>
Later mcp SDK and fast MCP seperated.

![alt text](readme-img/image-184.png)

![alt text](readme-img/image-185.png)
<br>
Evolution similar to wsgi and flask. Later flask was used.

*We will learn FastMCP, as it may become standard in future.*

*There is a connection between fastapi and fastmcp*

# Creating a local Travel Expense Tracker

![alt text](readme-img/image-178.png)
<br>How it will look.

## Basic Setup

![alt text](readme-img/image-186.png)

`pip instsall uv`
`uv init .`
`uv add fastmcp`
`fastmcp version`

## Creating the MCP server

[Src Code](readme-img/https://github.com/campusx-official/expense-tracker-mcp-server)

Add a demo code to *main.py*
```python
import random
from fastmcp import FastMCP

mcp = FastMCP("ExpenseTracker")

@mcp.tool
def roll_dice(n=1)-> list[int]:
    """Roll 'n' 6-sided dice and return results"""
    return [random.randint(1,6) for _ in range(n)]

if __name__ == "__main__":
    mcp.run()
```

<br>

### Running in dev mode

`uv run fastmcp dev main.py` to run server in devloper mode. It will open a **Postman** type interface but for MCP. (You need *npm* for this)
<br>
![alt text](readme-img/image-187.png)
<br>
Click on Connect and connect to server.

![alt text](readme-img/image-188.png)
<br>
You can see list of *tools* and use them.

### Running in prod mode

`uv run fastmcp run main.py` or `uv run main.py` to run for production mode.
<br>
![alt text](readme-img/image-189.png)

## Creating client

Now we need a client. We do not have a custom client so we will use a command to install client in claude desktop.<br>
`uv run fastmcp install claude-desktop main.py`
<br>
![alt text](readme-img/image-191.png)

![alt text](readme-img/image-192.png)
<br>
**An Error may occur**: Our server may not be listed after installing.
<br>
So, goto settings->Developer->Edit config. Edit *claude_cdesktop_config.json*

```
{
  "mcpServers": {
    "ExpenseTracker": {
      "command": "uv",
      "args": [
        "run",
        ...
}

```
We put absolute path of uv in `"command": "uv"`,
<br>
Run command:<br>
`> where uv`

You get:
```
C:\Users\Anurag\miniconda3\envs\mcp-env\Scripts\uv.exe
```

Restart the claude desktop. (Make sure the MCP server is running and  you are connected to internet)<br>
![alt text](readme-img/image-193.png)
Now you can see the *ExpenseTracker*
<br>
![alt text](readme-img/image-194.png)
<br>
Click *Allow*

# Features of ExpenseTracker

![alt text](readme-img/image-195.png)
<br>
We will implement first three. Rest H.W.

![alt text](readme-img/image-196.png)
<br>
We will store expenses in the DB. For production use a proper DB, not sqlite.

Make three tool functions.
<br>
```python
@mcp.tool()
def add_expense(date, amount, category, subcategory="", note=""):

@mcp.tool()
def list_expenses(start_date, end_date):

@mcp.tool()
def summarize(start_date, end_date, category=None):

```

**Restart claude Desktop**.

We can query like,<br>
![alt text](readme-img/image-197.png)

If claude categorizes an item today as 'Traveling', it may not do the same in future. So, we list all the categories and sub-categories in **categories.json**. From here claude can choose one.

```python
@mcp.resource("expense://categories", mime_type="application/json")<br>
def categories():
```

click the '+' button to add. Then select "Categories".
![alt text](readme-img/image-198.png)

![alt text](readme-img/image-199.png)<br>
You will get all the categories from json file.


# FasetAPI and Fast MCP

We can create FastMCP from FastAPI (and vice-versa - not in this lesson).<br>
![alt text](readme-img/image-201.png)

Say we have created app (REST based APIs) using FastAPI.<br>
`main.py` has functions.<br>
![alt text](readme-img/image-200.png)

We can convert this app to MCP server.<br>
![alt text](readme-img/image-202.png)

<br>