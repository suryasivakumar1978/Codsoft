tasks = []

while True:
    print("\n1. View task")
    print("2. Add task")
    print("3. Remove task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        if tasks:
            print("\nTasks:")
            for i, task in enumerate(tasks, 1):
                print(i, task)
        else:
            print("No tasks available")

    elif choice == "2":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added")

    elif choice == "3":
        if tasks:
            print("\nTasks:")
            for i, task in enumerate(tasks, 1):
                print(i, task)

            num = int(input("Enter task number to remove: "))

            if 1 <= num <= len(tasks):
                tasks.pop(num - 1)
                print("Task removed")
            else:
                print("Invalid number")
        else:
            print("No tasks to remove")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")