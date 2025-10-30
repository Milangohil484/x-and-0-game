class BinarytreeNode:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def insert(root,newvalue):
    if root is None:
        root=BinarytreeNode(newvalue)
        return root
    if newvalue<root.data:
        root.left=insert(root.left,newvalue)
    elif newvalue>root.data:
        root.right=insert(root.right,newvalue)
    return root
def preorder(root):
    if root is None:
        return 
    preorder(root.left)
    preorder(root.right)
    print(root.data)
root = None
while True:
    print("\nChoose an option:")
    print("1. Insert node")
    print("2. Preorder traversal")
    print("3. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        val = int(input("Enter value to insert: "))
        root = insert(root, val)
    elif choice == 2:
        print("Preorder traversal:")
        preorder(root)
    elif choice == 3:
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")
