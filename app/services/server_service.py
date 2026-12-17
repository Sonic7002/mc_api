from ..core import cli
from ..core.util import  get_state

class ServerService:

    def __init__(self):
        self.cli = cli

    def list_servers(self):
        servers = self.cli.list_servers()
        return servers

    def start_server(self, name: str):
        output = self.cli.start_server_and_machine(name)
        print(output)

    def stop_server(self, name: str):
        if get_state(name) == "Available":
            output = self.cli.stop_server(name)
            print(output)
            self.cli.stop_machine(name)
        else:
            raise ValueError(f"Server is not running.")