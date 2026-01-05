class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

head = Node(10)
second = Node(20)
head.next = second
second.prev = head

new = Node(30)
second.next = new
new.prev = second
