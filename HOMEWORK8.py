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
    else:
        root.right = insert(root.right, value)

    return root


def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


root = None

while True:

    print("\n MENU ")
    print("1. Create tree")
    print("2. Preorder traversal")
    print("3. Inorder traversal")
    print("4. Postorder traversal")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        n = int(input("How many nodes do you want to add? "))

        for i in range(n):
            value = int(input("Enter the value of the node: "))
            root = insert(root, value)

    elif choice == "2":

        print("Preorder:")
        preorder(root)
        print()

    elif choice == "3":

        print("Inorder:")
        inorder(root)
        print()

    elif choice == "4":

        print("Postorder:")
        postorder(root)
        print()

    elif choice == "5":

        print("Program Ended")
        break

    else:

        print("Invalid Choice")