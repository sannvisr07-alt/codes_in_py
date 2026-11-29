"""Group E-1: Binary Search Tree - insert, delete, search and longest path.

Longest path here means the longest path from the root down to a leaf.
Duplicate values are not inserted.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)
    return root


def search(root, value):
    if root is None:
        return False
    if value == root.data:
        return True
    if value < root.data:
        return search(root.left, value)
    return search(root.right, value)


def delete(root, value):
    if root is None:
        return None
    if value < root.data:
        root.left = delete(root.left, value)
    elif value > root.data:
        root.right = delete(root.right, value)
    else:
        # no child or one child
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        # two children: copy the smallest value of the right subtree
        successor = root.right
        while successor.left:
            successor = successor.left
        root.data = successor.data
        root.right = delete(root.right, successor.data)
    return root


def longest_path(root):
    if root is None:
        return []
    left = longest_path(root.left)
    right = longest_path(root.right)
    return [root.data] + (left if len(left) >= len(right) else right)


def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.data] + inorder(root.right)


root = None
for item in input("Enter values separated by spaces: ").split():
    root = insert(root, int(item))

while True:
    print("\nTree (inorder):", inorder(root))
    print("1. Insert  2. Delete  3. Search  4. Longest path  5. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        root = insert(root, int(input("Value to insert: ")))
    elif choice == "2":
        value = int(input("Value to delete: "))
        if search(root, value):
            root = delete(root, value)
            print(value, "deleted")
        else:
            print(value, "not found")
    elif choice == "3":
        value = int(input("Value to search: "))
        print(value, "found" if search(root, value) else "not found")
    elif choice == "4":
        path = longest_path(root)
        if path:
            print("Longest path:", " -> ".join(map(str, path)))
            print("Length in edges:", len(path) - 1)
        else:
            print("Tree is empty")
    elif choice == "5":
        break
    else:
        print("Invalid choice")
