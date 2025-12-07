# How to MCP

[Youtube](https://www.youtube.com/watch?v=y-uPv3ltOTY&list=PLKnIA16_Rmva_oZ9F4ayUu9qcWgF7Fyc0&index=5)

## Contents
1. [Stratagy](#stratagy)
2. [Plan of Action](#plan-of-action)
3. [Connectors](#connectors)
4. [Getting started](#getting-started)
5. [Connneting to MCP Servers](#connneting-to-mcp-servers)
    1. [Filesystem server](#filesystem-server)
    2. [Manim server](#manim-server)
        1. [Integration](#integration)
    3. [Google Drive](#google-drive)
    4. [Twitter](#twitter)
    5. [Weather MCP Server](#weather-mcp-server)
6. [Other MCP servers](#other-mcp-servers)
7. [H.W.](#hw)

# Stratagy

![alt text](readme-img/image-136.png)

# Plan of Action

![alt text](readme-img/image-137.png)<br>
We will do practical with local and remote servers.

# Connectors

![alt text](readme-img/image-138.png)
![alt text](readme-img/image-139.png)<br>

![alt text](readme-img/image-140.png)<br>
If Anthropic has to approve the non-anthopic servers, it wont be opensource.<br>
So, to connect to the private MCP servers we need the config file method.

# Getting started

![alt text](readme-img/image-141.png)
Install Claude Desktop

![alt text](readme-img/image-142.png)<br>
We can see the suppoted MCP server list. Click on *Add Connectors* to add MCP servers.

![alt text](readme-img/image-143.png)<br>
You can add *Remote(Web) or Local(Desktop extensions).*

[Goto Contents](#contents)

# Connneting to MCP Servers

## Filesystem Server
![alt text](readme-img/image-144.png)
<br>
Click on *ADD connectors*.

![alt text](readme-img/image-145.png)
![alt text](readme-img/image-146.png)<br>
Choose the directory. Enable and close.

![alt text](readme-img/image-147.png)<br>
You can see the list of tools. (Interanlly *tools/list* is called)

![alt text](readme-img/image-148.png)
![alt text](readme-img/image-149.png)

![alt text](readme-img/image-150.png)
![alt text](readme-img/image-151.png)
As above example you can make Filesystem MCP server to write in the directory.

[Goto Contents](#contents)

## Manim server

**Manim** is a python library to createa visualizations. 3Blue1Brown uses this python lib.

![alt text](readme-img/image-152.png)
<br>
Clone the Github repo. And follow readme.<br>

### Integration
![alt text](readme-img/image-153.png)<br>
We will use the config file method to connect to the server (as connector is not available for local servers).

![alt text](readme-img/image-154.png)<br>
Goto setting -> Developer -> Edit config.

![alt text](readme-img/image-155.png)
<br>
Locate the config json file. Copy paste and edit the paths.

![alt text](readme-img/image-156.png)
<br>
You will see the **Manim-server** in the list.

![alt text](readme-img/image-157.png)
<br>
Prompt

![alt text](readme-img/image-158.png)<br>
The generated video.

[Goto Contents](#contents)

## Google Drive

![alt text](readme-img/image-159.png)<br>
Sign-in is required

![alt text](readme-img/image-160.png)

![alt text](readme-img/image-161.png)
<br>
Prompt

![alt text](readme-img/image-162.png)

You can reaad only nor make any changes in the Drive.

[Goto Contents](#contents)

## Twitter

![alt text](readme-img/image-163.png)
<br>
Goto github

Login to X. 

![alt text](readme-img/image-164.png)
<br>
This is a local server. So config json. Same steps as Manim.<br>

![alt text](readme-img/image-165.png)
<br>
You have to get secret key.

![alt text](readme-img/image-166.png)
<br>
Goto Developer Portal

![alt text](readme-img/image-167.png)
<br>
Regenerate API key. Generate Acess token, Acess token Secret.

![alt text](readme-img/image-168.png)

Restart Claude Desktop

![alt text](readme-img/image-169.png)

![alt text](readme-img/image-170.png)
<br>
Prompt

![alt text](readme-img/image-171.png)
<br>
You can post tweet.

[Goto Contents](#contents)

## Weather MCP Server

![alt text](readme-img/image-172.png)

![alt text](readme-img/image-173.png)
<br>
Goto github follow readMe

![alt text](readme-img/image-174.png)
<br>
Create account on Accuweather and copy API key.

![alt text](readme-img/image-175.png)
<br>
Add config to config Json file

![alt text](readme-img/image-176.png)
<br>
Add the uvx path.

In *args* we are using github path, so it is a remote server.

Restart Claude desktop.

<img src="image-177.png" height=300>
<br>
We see it in list.

[Goto Contents](#contents)

# Other MCP servers

You can serach for MCP server on web.
Example:<br>
https://github.com/mctrinh/awesome-mcp-servers

# H.W.

Create the newsletter app disscussed earlier.

[Goto Contents](#contents)