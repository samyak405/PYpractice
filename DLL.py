class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DLL:
    def __init__(self):
        self.head = None

    def append(self ,data):
        newnode = Node(data)

        if self.head is None :
            self.head = newnode
            return
        temp = self.head

        while temp.next:
            temp = temp.next
        temp.next = newnode
        newnode.prev = temp
    def displayf(self):
        temp = self.head

        while temp:
            print (temp.data , end="<->")
            temp =temp.next
        print("None")
    def displayb(self):
        temp = self.head

        if temp is None:
            print("List is empty")
            return 

        while temp.next:
            temp = temp.next

        while temp:
            print(temp.data,end="<->")
            temp =temp.prev
        print("None")

