import json
from pathlib import Path

DEFAULT_FILE = Path.home() / ".todo_cli.json"


def load_tasks(path=DEFAULT_FILE):
    path = Path(path)
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks, path=DEFAULT_FILE):
    path = Path(path)
    with path.open("w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)
