class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SingleLinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        newNode = Node(data)
        if not self.head:
            self.head = newNode
            return
        cur = self.head

        # access to last one in list
        while cur.next:
            cur = cur.next
        
        cur.next = newNode

    def display(self):
        elements = []
        cur = self.head
        while cur:
            elements.append(str(cur.data))
            cur = cur.next
        return " -> ".join(elements) + " -> null"