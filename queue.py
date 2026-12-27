class Node:
    def __init__(self, data):
        self.data= data
        self.next = None

class Queue :
    def __init__(self):
        self.front = self.rear = None

    def enqueue(self,data):
        newnode =Node(data)

        if self.rear is None:
            self.front = self.rear = newnode

        else:
            self.rear.next =newnode
            self.rear = newnode

    def dequeue(self):
        if self.front is None:
            print("Queue empty")
            return
        print("Removed:",self.front.data)
        self.front = self.front.next

        if self.front is None:
            self.rear = None

    def display(self):
        if self.front is None:
            print("Queue emptu")
            return
        temp = self.front
        while temp :
            print(temp.data,end = "->")
            temp = temp.next

        print("None")
    def peek(self):
        if self.front is None:
            print("Queue Empty")

        else:
            print("front: ",self.front.data)

q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()
q.dequeue()
q.peek()
q.display()