import json

FILE_NAME = "todos.json"


def load_todos() -> list[dict]:
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_todo(todos: list[dict]) -> None:
    with open(FILE_NAME, "w") as f:
        json.dump(todos, f, indent=2)


def display_todos(todos: list[dict]) -> None:
    if not todos:
        print("\nNo tasks yet.")
        return

    print("\nYour tasks: ")
    for todo in todos:
        status = "✔" if todo["done"] else "⛔️"
        print(f"    {todo['id']}. [{status}] {todo['text']}")


def add_todo(todos: list[dict], text: str) -> None:
    new_todo = todos[-1]["id"] + 1 if todos else 1
    todo = {"id": new_todo, "text": text, "done": False}
    todos.append(todo)
    save_todo(todos)
    print(f"\nAdded: {text}")


def complete_todo(todos: list[dict], todo_id: int) -> None:
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            save_todo(todos)
            print(f"\nMarked as done: {todo['text']}")
            return
    print(f"\nNo task found with ID: {todo_id}.")


def delete_todo(todos: list[dict], todo_id: int) -> None:
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            save_todo(todos)
            print(f"\nDeleted: {todo['text']}")
            return
    print(f"\nNo task found with ID: {todo_id}.")


def get_id() -> int:
    while True:
        try:
            return int(input("Enter task ID: "))
        except ValueError:
            print("Please enter a valid number")


def main() -> None:
    todos = load_todos()

    while True:
        print("\nWhat would you like to do?")
        print(" 1. View all tasks")
        print(" 2. Add a task")
        print(" 3. Complete a task")
        print(" 4. Delete a task")
        print(" q. Quit")

        choice = input("\nChoose (1,2,3,4,q): ").strip()

        if choice == "q":
            print("Goodbye!")
            break
        elif choice == "1":
            display_todos(todos)
        elif choice == "2":
            text = input("Enter task: ").strip()
            if text:
                add_todo(todos, text)
            else:
                print("Task cannot be empty")
        elif choice == "3":
            display_todos(todos)
            complete_todo(todos, get_id())
        elif choice == "4":
            display_todos(todos)
            delete_todo(todos, get_id())
        else:
            print("Invalid choice. Pleas enter 1,2,3,4 or q")


if __name__ == "__main__":
    main()
