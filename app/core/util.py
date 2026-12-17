from .cli import list_servers

def get_name(name: str):
    servers = list_servers()
    for server in servers:
        if server['displayName'] == name:
            return server['name']
    raise ValueError(f"Server with name '{name}' not found.")

def get_state(name: str):
    servers = list_servers()
    for server in servers:
        if server['name'] == name:
            return server['state']
    raise ValueError(f"Server with name '{name}' not found.")