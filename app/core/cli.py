
import subprocess
import os
import json
from dotenv import load_dotenv

load_dotenv()

# Go from app/core/ up to the project root
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

GH_PATH = os.path.join(BASE_DIR, ".local", "bin", "gh")


def run_gh(args: list[str]):
    if not os.path.isfile(GH_PATH):
        raise FileNotFoundError(f"GitHub CLI not found at: {GH_PATH}")

    if not os.access(GH_PATH, os.X_OK):
        raise PermissionError(f"GitHub CLI is not executable: {GH_PATH}")

    result = subprocess.run(
        [GH_PATH, *args],
        capture_output=True,
        text=True,
        env=os.environ.copy()
    )

    if result.returncode != 0:
        raise RuntimeError(
            f"GitHub CLI command failed.\n"
            f"Command: {args}\n"
            f"Error: {result.stderr}"
        )

    return result.stdout


def start_server_and_machine(name: str):
    return run_gh([
        "codespace", "ssh", "-c", name, "--",
        "cd /workspaces/minecraft_server && ./launch.sh"
    ])


def stop_server(name: str):
    return run_gh([
        "codespace", "ssh", "-c", name, "--",
        "cd /workspaces/minecraft_server && ./stop.sh"
    ])


def stop_machine(name: str):
    run_gh(["codespace", "stop", "-c", name])


def list_servers():
    output = run_gh([
        "codespace", "list",
        "--json", "name,displayName,repository,state"
    ])
    return json.loads(output)
