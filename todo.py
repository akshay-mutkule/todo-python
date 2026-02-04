# Simple To-Do List Program

todo_list = []

def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        task = input("Enter the task: ")
        todo_list.append(task)
        print("✅ Task added successfully!")

    elif choice == "2":
        if not todo_list:
            print("📭 No tasks in the list.")
        else:
            print("\n📌 Your Tasks:")
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        if not todo_list:
            print("❌ No tasks to delete.")
        else:
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task}")
            try:
                delete_index = int(input("Enter task number to delete: "))
                removed_task = todo_list.pop(delete_index - 1)
                print(f"🗑️ Task '{removed_task}' deleted!")
            except (ValueError, IndexError):
                print("⚠️ Invalid task number.")

    elif choice == "4":
        print("👋 Exiting To-Do List. Goodbye!")
        break

    else:
        print("⚠️ Please enter a valid choice (1-4).")
