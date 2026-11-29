"""Group D-2: Delete from the beginning, a given position and the end
of a doubly linked list. Positions start at 1.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        new_node.prev = current

    def remove(self, node):
        """Unlink one node from the list."""
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        print("Deleted", node.data)

    def delete_beginning(self):
        if self.head is None:
            print("List is empty")
            return
        self.remove(self.head)

    def delete_position(self, position):
        current = self.head
        count = 1
        while current and count < position:
            current = current.next
            count += 1
        if current is None or position < 1:
            print("Invalid position")
            return
        self.remove(current)

    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return
        current = self.head
        while current.next:
            current = current.next
        self.remove(current)

    def display(self):
        current = self.head
        items = []
        while current:
            items.append(str(current.data))
            current = current.next
        print("List:", " <-> ".join(items) if items else "empty")


dll = DoublyLinkedList()
for item in input("Enter elements separated by spaces: ").split():
    dll.insert_end(int(item))

while True:
    dll.display()
    print("\n1. Delete beginning  2. Delete position  3. Delete end  4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        dll.delete_beginning()
    elif choice == "2":
        dll.delete_position(int(input("Enter position: ")))
    elif choice == "3":
        dll.delete_end()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
