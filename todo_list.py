import json
from pathlib import Path

tasks_file = Path(__file__).with_name("tasks.json")


def load_tasks_from_file():
    if not tasks_file.exists():
        return []

    with tasks_file.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks_to_file():
    with tasks_file.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


tasks = load_tasks_from_file()


def show_tasks():
    if not tasks:
        print("No tasks yet!.")
        return

    print("= Task list ========")
    for i, task in enumerate(tasks):
        task_status = "x" if task["done"] else ""

        print(f"{i}. {task['title']} [{task_status}]")
    print("====================")


def add_task():
    task = input("Enter task: ")
    tasks.append({"title": task, "done": False})
    save_tasks_to_file()


def delete_task():
    target = input("Enter task index (only number): ")
    try:
        idx = int(target)
    except ValueError:
        print("Please enter a number!")
        return
    if not (0 <= idx < len(tasks)):
        print("Invalid Index!")
        return
    tasks.pop(idx)
    save_tasks_to_file()


def toggle_task():
    target = input("Enter task index (only number): ")

    try:
        idx = int(target)
    except ValueError:
        print("Please enter a number!")
        return
    if not (0 <= idx < len(tasks)):
        print("Invalid Index!")
        return
    tasks[idx]["done"] = not tasks[idx]["done"]
    save_tasks_to_file()


def main():
    while True:
        print("1. show tasks")
        print("2. add task")
        print("3. delete task")
        print("4. toggle task")
        print("5. exit")

        user_choice = input("Enter event number: ")

        if user_choice == "1":
            show_tasks()
        elif user_choice == "2":
            add_task()
        elif user_choice == "3":
            delete_task()
        elif user_choice == "4":
            toggle_task()
        elif user_choice == "5":
            break
        else:
            print("Invalid event number!")


if __name__ == "__main__":
    main()
