# To-Do List Manager in Python

tasks = []

def show_menu():
    print("\n📌 To-Do List Menu")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print(f"✅ Task '{task}' added.")

    elif choice == "2":
        if not tasks:
            print("⚠️ No tasks found!")
        else:
            print("\n📋 Your Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        if not tasks:
            print("⚠️ No tasks to delete!")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            try:
                delete_index = int(input("Enter task number to delete: ")) - 1
                removed = tasks.pop(delete_index)
                print(f"🗑️ Task '{removed}' deleted.")
            except (ValueError, IndexError):
                print("❌ Invalid selection.")

    elif choice == "4":
        print("👋 Exiting... Goodbye!")
        break
    else:
        print("❌ Invalid choice. Try again.")
