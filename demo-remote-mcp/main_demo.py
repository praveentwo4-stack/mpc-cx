# Demo Remote MCP

from fastmcp import FastMCP
import os
import random
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")
CATEGORIES_PATH = os.path.join(os.path.dirname(__file__), "categories.json")

mcp = FastMCP("DemoRemoteMcp")

# Demo code
@mcp.tool
def roll_dice(n=1)-> list[int]:
    """Roll 'n' number of  6-sided dice and return results of all dice in a list"""
    return [random.randint(1,6) for _ in range(n)]

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    # mcp.run()    
