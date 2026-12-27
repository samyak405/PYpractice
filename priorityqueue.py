class Node:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.head = None

    def enqueue(self, data, priority):
        newnode = Node(data, priority)

        if self.head is None or priority < self.head.priority:
            newnode.next = self.head
            self.head = newnode
            return

        temp = self.head

        while temp.next and temp.next.priority <= priority:
            temp = temp.next

        newnode.next = temp.next
        temp.next = newnode

    def dequeue(self):
        if self.head is None:
            print("Queue is empty")
            return

        print("Removed:", self.head.data)
        self.head = self.head.next

    def display(self):
        temp = self.head

        if temp is None:
            print("Queue is empty")
            return

        while temp:
            print(temp.data, "Priority:", temp.priority)
            temp = temp.next


pq = PriorityQueue()

pq.enqueue("Rahul", 3)
pq.enqueue("Amit", 1)
pq.enqueue("Priya", 2)

pq.display()
pq.dequeue()
pq.display()