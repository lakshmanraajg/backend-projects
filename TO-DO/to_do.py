import os

FILENAME = "tasks.txt"

def load_tasks():
    """Load tasks from file if it exists."""
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r", encoding="utf-8") as f:
        tasks = [line.strip() for line in f if line.strip()]
    return tasks

def save_tasks(tasks):
    """Save tasks to file safely."""
    with open(FILENAME, "w", encoding="utf-8") as f:
        f.write("\n".join(tasks))

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet!")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task():
    task = input("Enter a new task: ").strip()
    if not task:
        print("Task cannot be empty!")
        return
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print("Task added!")

def mark_done():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to mark.")
        return
    list_tasks()
    try:
        num = int(input("Enter task number to mark as done: "))
        if 1 <= num <= len(tasks):
            tasks[num-1] = tasks[num-1] + " ✔"
            save_tasks(tasks)
            print("Task marked as done!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def remove_task():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to remove.")
        return
    list_tasks()
    try:
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num-1)
            save_tasks(tasks)
            print(f"Removed: {removed}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n--- To-Do List ---")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Remove task")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            list_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            remove_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again!")

if __name__ == "__main__":
    main()
