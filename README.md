# todo-cli

A tiny command-line to-do manager written in Python. Tasks are saved in a JSON file in your home folder.

## Features
- Add, list, complete, and delete tasks
- Persistent storage (`~/.todo_cli.json`)
- Unit tests with pytest

## Setup
```bash
git clone https://github.com/<your-username>/todo-cli.git
cd todo-cli
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage
```bash
python main.py add "Finish lab file"
python main.py list
python main.py done 1
python main.py delete 1
```

## Run tests
```bash
pytest
```

## Project structure
```
todo-cli/
├── main.py          # entry point
├── todo/
│   ├── cli.py       # argument parsing
│   ├── core.py      # task logic
│   └── storage.py   # JSON load/save
└── tests/
    └── test_core.py
```

## License
MIT
