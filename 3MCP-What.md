# What is MCP
## Contents
1. [Architecture](#architecture)
    1. [ Benefits of architecture](#benefits-of-architecture)
    2. [Premitives](#premitives)
    3. [Operations supported for primitives](#operations-supported-for-primitives)
    4. [MCP Data layer](#mcp-data-layer)
        1. [JSON RPC](#json-rpc)
        2. [Syntax of JSON RPC](#syntax-of-json-rpc)
        3. [Why JSON RPC instead of REST](#why-json-rpc-instead-of-rest)
    5. [MCP Transport Layer](#mcp-transport-layer)
        1. [STDIO](#stdio)
        2. [HTTP+SSE](#httpsse)
2. [MCP Lifecycle](#mcp-lifecycle)
    1. [Initialization Phase](#initialization-phase)
    2. [Version Negotiation](#version-negotiation)
    3. [Capability Negotiation](#capability-negotiation)
3. [Operation Phase](#operation-phase)
4. [Capability Discovery](#capability-discovery)
5. [Shutdown Phase](#shutdown-phase)
6. [Ping](#ping)
    1. [Error Codes](#error-codes)
7. [Timeout](#timeout)

# Architecture

![alt text](readme-img/image-69.png)

**Simple expaination**

![alt text](readme-img/image-70.png)<br>
Host is connected with a LLM.

Query -> HOST(check if LLM has answer) -> LLM(No answer. Goto Github server) -> HOST -> GITHUB server(Return info to host) -> HOST(pass info to LLM) -> LLM(Frame an answer) -> HOST

![alt text](readme-img/image-71.png)
Host interacts with MCP server using MCP client. Client converts the high level query to MCP compatible query and vice-versa. 

![alt text](readme-img/image-72.png)
Each server has different client to interact one on one. Github server will have its own client, Slack server will have its own client, and so on.

[Goto Contents](#contents)

## Benefits of architecture

![alt text](readme-img/image-73.png)

## Premitives

![alt text](readme-img/image-74.png)<br>
Each server provides three types of premitives.

Say Github server can tell how many repos, issues, how many commits - they are 3 *Tool primitives*.

Static resources = Resources
Dynamic resources = Tools

![alt text](readme-img/image-75.png)<br>
Host looks for tool that can create issue.

![alt text](readme-img/image-76.png)<br>
Guidlines to create prompt.

![alt text](readme-img/image-77.png)<br>
LLm sees the guidelines and creates prompt.

## Operations supported for primitives.

![operations](readme-img/image-78.png)

![alt text](readme-img/image-79.png)

[Goto Contents](#contents)

## MCP Data layer

![alt text](readme-img/image-80.png)

### JSON RPC

![alt text](readme-img/image-81.png)

![alt text](readme-img/image-82.png)

![alt text](readme-img/image-83.png)

[Goto Contents](#contents)

### Syntax of JSON RPC

![alt text](readme-img/image-84.png)
![alt text](readme-img/image-85.png)
Same ID is used for sending response.

![alt text](readme-img/image-86.png)
![alt text](readme-img/image-87.png)

![alt text](readme-img/image-88.png)
![alt text](readme-img/image-89.png)

![alt text](readme-img/image-90.png)
![alt text](readme-img/image-91.png)

![alt text](readme-img/image-92.png)
![alt text](readme-img/image-93.png)

![alt text](readme-img/image-94.png)
Notification can be from server to client/ Client to server. (No reponse is ent back.)

![alt text](readme-img/image-95.png)

[Goto Contents](#contents)

### Why JSON RPC instead of REST

![alt text](readme-img/image-96.png)<br>
REST has lot of metadata. JSON RPC is lightweight.<br>
Bi-directional - Server to Client and Vice-Versa<br>
Transport - Protocol used for communication. Agnostic - Does'nt matter HTTP, TCP, etc<br>
Batching - Multiple REquests to server<br>

## MCP Transport Layer

![alt text](readme-img/image-97.png)

![alt text](readme-img/image-98.png)

Local Server: example is filesystem server(Tells about files in the system).<br>
Remote Server: Github Server.

### STDIO
![alt text](readme-img/image-99.png)
![alt text](readme-img/image-100.png)

Client has control of server's STDIO.
Sequence of RPC msgs Claude Desktop -> Filesystem server -> Claude Desktop

![alt text](readme-img/image-101.png)

### HTTP+SSE

![alt text](readme-img/image-102.png)

**SSE**

![alt text](readme-img/image-103.png)

*Transport agnostic: JSON RPC can be use with both Stdio and HTTP. In future other protocol can also be used.*

## Architecture Summary

![alt text](readme-img/image-104.png)

[Goto Contents](#contents)

# MCP Lifecycle

![alt text](readme-img/image-105.png)

Session is time between start and end of a connection.

![alt text](readme-img/image-106.png)

[Goto Contents](#contents)

## Initialization Phase

![alt text](readme-img/image-107.png)
![alt text](readme-img/image-108.png)
![alt text](readme-img/image-109.png)
![alt text](readme-img/image-110.png)

![alt text](readme-img/image-111.png)

[Goto Contents](#contents)

### Demo

Installed Claude Desktop and FIlesystem MCP server in it.

![alt text](readme-img/image-112.png)<br>
Command for filtering and beautifying logs.

![alt text](readme-img/image-113.png)<br>
Upon starting claude initialization will happen.<br>
You will see CLIENT ->  SERVER, CLIENT -> SERVER

[Goto Contents](#contents)

## Version Negotiation
![alt text](readme-img/image-114.png)
Client checks if the response from server has a supporting protocol. If yes then connection is established.

## Capability Negotiation
![alt text](readme-img/image-115.png)<br>

Client Capability:-<br>
roots: Client gives access of the project filesystem to server so that server is able to make any changes. <br>
sampling: Server can make client work when required.<br>
elicitaion: Server asks for some incomplete info from Client.<br>

Server Capability:-<br>
logging: Server logs steps and sends to client.<br>

listchange: During a session a new tool/resource is added to server. Server notifies client.<br>
subscribe: Notification from server to client when there is change in a resource.<br>

[Goto Contents](#contents)

# Operation Phase

![alt text](readme-img/image-116.png)

# Capability Discovery

![alt text](readme-img/image-117.png)<br>
Just after initialization client sends a RPC msg(tools/list, prompts/list, resoure/list) to server get list of capabilitiies supported by server. Server responds with the list(eg. read_file).

![alt text](readme-img/image-118.png)
ISince server doe'nt have the prompt and resource capbilities it responds with *message not found*.<br>

![alt text](readme-img/image-119.png)
![alt text](readme-img/image-120.png)
When user gives a task client searches the capable tools to use.

[Goto Contents](#contents)

# Shutdown Phase

![alt text](readme-img/image-121.png)
Client has control of server's STDIO.<br>

Clinet initiates<br>
![alt text](readme-img/image-122.png)

Server initiated.(typo)<br>
![alt text](readme-img/image-123.png)

![alt text](readme-img/image-124.png)

![alt text](readme-img/image-125.png)<br>
When you close the claude desktop.

[Goto Contents](#contents)

# Ping

![alt text](readme-img/image-126.png)
![alt text](readme-img/image-127.png)

[Goto Contents](#contents)

# Error Handling

![alt text](readme-img/image-128.png)
![alt text](readme-img/image-129.png)

[Goto Contents](#contents)

## Error Codes

![alt text](readme-img/image-130.png)

[Goto Contents](#contents)

# Timeout

![alt text](readme-img/image-131.png)

![alt text](readme-img/image-132.png)

![alt text](readme-img/image-133.png)

![alt text](readme-img/image-134.png)<br>
Client sends

![alt text](readme-img/image-135.png)<br>
Server sends

[Goto Contents](#contents)
