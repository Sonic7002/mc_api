import subprocess
import os
from dotenv import load_dotenv
import json

load_dotenv()


def start_server_and_machine(name: str):
    result = subprocess.run(
        ["gh", "codespace", "ssh", "-c", f"{name}", "--", "cd /workspaces/minecraft_server && ./launch.sh"],
        capture_output=True,
        text=True,
        env=os.environ
    )
    if(result.returncode != 0):
        raise ValueError(f"Error starting server: {result.stderr}")
    return result.stdout

def stop_server(name: str):
    result = subprocess.run(
        ["gh", "codespace", "ssh", "-c", f"{name}", "--", "cd /workspaces/minecraft_server && ./stop.sh"],
        capture_output=True,
        text=True,
        env=os.environ
    )
    if(result.returncode != 0):
        raise ValueError(f"Error stopping server: {result.stderr}")
    return result.stdout

def stop_machine(name: str):
    result =subprocess.run(
        ["gh", "codespace", "stop","-c", f"{name}"],
        capture_output=True,
        text=True,
        env=os.environ
    )
    if(result.returncode != 0):
        raise ValueError(f"Error stopping machine: {result.stderr}")

def list_servers():
    result = subprocess.run(
        ["gh", "codespace", "list", "--json", "name,displayName,repository,state"],
        capture_output=True,
        text=True,
        env=os.environ
    )
    if(result.returncode != 0):
        raise ValueError(f"Error listing servers: {result.stderr}")

    servers = json.loads(result.stdout)

    return servers