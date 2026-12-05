# Socket Ninja
![Course: Computer Communication Networks](https://img.shields.io/badge/Course-Computer%20Communication%20Networks-blue?style=flat-square)
![Python Version](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2Fwdiz25%2Fsockets_game%2Frefs%2Fheads%2Fmain%2Fpyproject.toml&style=flat-square)

This project demonstrates the client-server model in networking. The server side of the connection displays a Pygame interface for the game. A client either on the same host or within the LAN sends the keystrokes to the server for game input. The goal of the game is to catch every falling object. If you miss one, it's game over.

<center><video width="70%" controls src="assets/game_demo.mp4" title="Demonstration of Server Side"></video></center>

When the user starts the server, they will be given the device's IP address for the client to connect to. Once the client starts, the user is prompted to enter this IP address. To connect to the server on localhost users can skip this step and press enter.

Once connected, WASD moves the bucket around the screen, Enter pauses/resumes the game, and Esc exits the game ending both the client and server processes.

By default the game uses port 5000. If you need to change this port due to another process or firewall rules, modifying `const.py` will change it for both the client and the server.

## How to Run

### Option A: uv (recommended)
uv installs the correct Python version and all dependencies automatically.
```
uv sync
uv run server.py
uv run client.py
```

### Option B: pip
The following instructions were tested on Kent State library computers and may not work for all devices. Using uv is the recommended method for running this program.
```
py install 3.12
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install keyboard pygame
python server.py
python client.py
```