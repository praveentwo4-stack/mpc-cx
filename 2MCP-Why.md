# Intro

# LLMs
![alt text](readme-img/image-43.png)

# Waves of Adoption

![alt text](readme-img/image-44.png)

![alt text](readme-img/image-45.png)

![alt text](readme-img/image-46.png)

# The Problem of fragmentation

![alt text](readme-img/image-47.png)

# The Vision vs Reality

![alt text](readme-img/image-48.png)

# The context

![alt text](readme-img/image-49.png)

## Example

![alt text](readme-img/image-50.png)

Say we need to create a two factor authentication system. We will collect context from:
- JIRA - The Bug
- Latest code from GIthub
- the schema of DB 
- The Security specs frin G-Drive
- Discussions from SLack

We copy-paste this info/context from thse sources to the LLM.

## Copy-Paste Hell

![alt text](readme-img/image-52.png)

In bigger project this is tedious.

What if the LLM itself copy-pastes these info.

# The Solution

## Function calling

We tell which function to call to do a task, provide the arguments.<br>
![alt text](readme-img/image-53.png)

## Tools

Tools(functions) for different tasks was a revoutionary idea.<br>
![alt text](readme-img/image-54.png)

## Implicatons of tools

Companies build tools<br>
![alt text](readme-img/image-55.png)

Private firms also did the same<br>
![alt text](readme-img/image-56.png)

![alt text](readme-img/image-57.png)

# The New Scenario

![alt text](readme-img/image-58.png)

## Problem with tools

![alt text](readme-img/image-60.png)

**Integration Problem**<br>
We will need to write code for all the internal tasks.
Each tool needs own auhthentication, data formats, Error handling, etc.

If there are N chatbots and M tools, you need to make *NxM* integrations.

![alt text](readme-img/image-61.png)

## The solution

![alt text](readme-img/image-62.png)

# Enter MCP: The solution

MCP is like a client(a AI chatbot) connacted to different server(Slack, Github, G-Drive). <br>
![alt text](readme-img/image-63.png)

The communcation protocol between the client-server is MCP.
The MCP documentaion tells that we can write code to implement MCP. But Claude give pre-build functions as a library.

If we write code as follows.<br>
![alt text](readme-img/image-64.png)

If we use library we doo not need to write client code, server does it for you.<br>
![alt text](readme-img/image-65.png)

The Client has to just connect to the server and use same language MCP.<br>
![alt text](readme-img/image-66.png)

## Benefits

![alt text](readme-img/image-67.png)

If there are N clients and M servers(tools) we need N+M integrations. 

Server does maintainence.

Secure, as all the secrets are in config json file at one place.

# MCP Ecosystem

![alt text](readme-img/image-68.png)

Big chatbots apps supprting MCP. So pressure on others to adopt MCP is there.

In future AI users will do the tasks using AI. To interact with these tools we need MCP servers.

