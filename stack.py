class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self,data):
        newnode=Node(data)
        newnode.next = self.top
        self.top = newnode

    def pop(self):
        if self.top is None:
            print("stack empty")
            return
        print("popped",self.top.data)
        self.top = self.top.next

    def peek(self):
        if self.top is None:
            print("stack empty")
        else:
            print("top",self.top.data)

    def display(self):
        if self.top is None:
            print("stack is empty")
            return
        temp = self.top

        while temp:
            print(temp.data)
            temp = temp.next


s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()
s.peek()
s.pop()
s.display()