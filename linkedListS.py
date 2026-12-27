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
    def search(self,key):
        temp = self.head

        while temp:
            if temp.data == key:
                print("Element Found")
                return 
            temp = temp.next

        print("Element Notfound")

    def delete(self,key):
        if self.head is None:
            print("List empty")

        if self.head == key:
            self.head = self.head.next
            return

        temp = self.head 

        while temp :
            if temp.next.data == key:
                temp.next = temp.next.next
                print("deleted")
                return
            temp = temp.next
            

s = SLL()

s.append(10)
s.append(20)
s.append(30)

s.delete(30)

s.display()
