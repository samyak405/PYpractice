class Node:
    def __init__(self,data):
        self.data = data
        self.right = None
        self.left = None

class BST:
    def __init__(self):
        self.root = None

    def insert (self,data):
        newnode = Node(data)

        if self.root is None:
            self.root = newnode

        temp= self.root

        while True:
            if data<temp.data:
                if temp.left is None:
                    temp.left = newnode
                    return
                temp = temp.left
            elif data> temp.data:
                if temp.right is None:
                    temp.right = newnode
                temp = temp.right
            else:
                print("dupli value")
                return

    def inoder(self,root):
        if root:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)

    def preorder(self,root):
        if root:

            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.rigt)
    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data,end=" ")

    def search(self ,root, key):
        if root is None:
            return False
        if root.data == key:
            return True
        if key < root.data:
            return self.search(root.left,key)
        
        return self.search(root.right,key)
    def count_above(self ,root, lim):
        if root is None:
            return 0
        if root.data>lim:
            count =1

        return count + self.count_above(root.left , lim)
    def findmin(self,root):
        if root is None:
            return None
        while root.left is not None:
            root = root.left
        return root.data
    def findmax(self,root):
        if root is None:
            return None
        while root.right is not None:
            root = root.right
        return root.data
    
bst = BST()

for x in [50, 30, 70, 20, 40, 60, 80]:
    bst.insert(x)

print("Inorder:")
bst.inorder(bst.root)

print("\nPreorder:")
bst.preorder(bst.root)

print("\nPostorder:")
bst.postorder(bst.root)

print("\nSearch 40:", bst.search(bst.root, 40))