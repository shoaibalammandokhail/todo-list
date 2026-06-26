# ================================
# DecodeLabs - Project 1: To-Do List
# ================================

my_tasks = []  # Empty list to store tasks

def add_task():
    task = input("Enter a new task: ")
    my_tasks.append(task)
    print(f"Task added: '{task}'")

def view_tasks():
    if len(my_tasks) == 0:
        print("No tasks available.")
    else:
        print("\nYour To-Do List:")
        for index, task in enumerate(my_tasks, start=1):
            print(f"  {index}. {task}")
    print()

def main():
    print("DecodeLabs To-Do List App")
    print("=" * 30)

    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Exit")

        choice = input("\nEnter your choice (1/2/3): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print("Exiting the app. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()