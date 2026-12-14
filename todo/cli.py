import argparse

from .core import add_task, complete_task, delete_task
from .storage import load_tasks, save_tasks


def build_parser():
    parser = argparse.ArgumentParser(prog="todo", description="A tiny to-do manager.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a new task")
    p_add.add_argument("title", help="Task description")

    sub.add_parser("list", help="List all tasks")

    p_done = sub.add_parser("done", help="Mark a task as done")
    p_done.add_argument("id", type=int)

    p_del = sub.add_parser("delete", help="Delete a task")
    p_del.add_argument("id", type=int)

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    tasks = load_tasks()

    try:
        if args.command == "add":
            task = add_task(tasks, args.title)
            print(f"Added #{task['id']}: {task['title']}")
        elif args.command == "list":
            if not tasks:
                print("No tasks yet.")
            for t in tasks:
                mark = "x" if t["done"] else " "
                print(f"[{mark}] {t['id']}. {t['title']}")
        elif args.command == "done":
            task = complete_task(tasks, args.id)
            print(f"Completed #{task['id']}: {task['title']}")
        elif args.command == "delete":
            task = delete_task(tasks, args.id)
            print(f"Deleted #{task['id']}: {task['title']}")
    except (ValueError, KeyError) as e:
        print(f"Error: {e.args[0]}")
        return 1

    save_tasks(tasks)
    return 0
