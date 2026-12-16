from ..core import cli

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
        output = self.cli.stop_server(name)
        print(output)
        self.cli.stop_machine(name)