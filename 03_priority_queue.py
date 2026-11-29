"""Group C-2: Priority queue using an array (list).

Elements are kept in order from highest to lowest priority.
A bigger number means a higher priority.
Deletion removes the element with the lowest priority (the last one).
"""

queue = []  # each item is (value, priority)


def insert(value, priority):
    position = 0
    while position < len(queue) and queue[position][1] >= priority:
        position += 1
    queue.insert(position, (value, priority))


def delete_lowest():
    if not queue:
        print("Queue is empty")
        return
    value, priority = queue.pop()
    print("Deleted", value, "with priority", priority)


def display():
    if not queue:
        print("Queue is empty")
        return
    for value, priority in queue:
        print("Value:", value, " Priority:", priority)


while True:
    print("\n1. Insert  2. Delete lowest  3. Display  4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        value = input("Enter value: ")
        priority = int(input("Enter priority: "))
        insert(value, priority)
    elif choice == "2":
        delete_lowest()
    elif choice == "3":
        display()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
