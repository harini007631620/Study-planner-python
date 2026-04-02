import json

tasks = []

# Load tasks from file
def load_tasks():
    global tasks
    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
    except:
        tasks = []

# Save tasks to file
def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

# Add task
def add_task():
    subject = input("Enter subject: ")
    time = input("Enter time: ")
    priority = input("Enter priority (High/Medium/Low): ")

    task = {
        "subject": subject,
        "time": time,
        "priority": priority,
        "done": False
    }

    tasks.append(task)
    save_tasks()
    print("Task added!")

# View tasks
def view_tasks():
    if len(tasks) == 0:
        print("No tasks found.")
    else:
        for i in range(len(tasks)):
            t = tasks[i]
            status = "Done" if t["done"] else "Pending"
            print(i+1, ".", t["subject"], "-", t["time"], "-", t["priority"], "-", status)

# Mark task as done
def mark_done():
    view_tasks()
    n = int(input("Enter task number: ")) - 1
    if n >= 0 and n < len(tasks):
        tasks[n]["done"] = True
        save_tasks()
        print("Task marked as done.")
    else:
        print("Invalid number.")

# Delete task
def delete_task():
    view_tasks()
    n = int(input("Enter task number to delete: ")) - 1
    if n >= 0 and n < len(tasks):
        tasks.pop(n)
        save_tasks()
        print("Task deleted.")
    else:
        print("Invalid number.")

# Main program
load_tasks()

while True:
    print("\n--- Study Planner ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
