"""Group D-1: Search an element in a singly linked list and show its location."""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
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

    def search(self, key):
        current = self.head
        position = 1
        while current:
            if current.data == key:
                return position
            current = current.next
            position += 1
        return None


linked_list = LinkedList()
for item in input("Enter elements separated by spaces: ").split():
    linked_list.insert_end(int(item))

key = int(input("Enter element to search: "))
location = linked_list.search(key)

if location is None:
    print(key, "not found")
else:
    print(key, "found at position", location)
