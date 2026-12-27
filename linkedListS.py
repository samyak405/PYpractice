class Node :
    def __init__(self,data):
        self.data = data
        self.next = None
class SLL:
    def __init__(self):
        self.head = None

    def append(self, data):
        newnode = Node(data)

        if self.head is None :
            self.head = newnode
        else:
            temp = self.head
            while temp.next:
                temp =temp.next
            temp.next= newnode
    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.data,end="->")
            temp = temp.next
        print("None")

s = SLL()

s.append(10)
s.append(20)
s.append(30)

s.display()