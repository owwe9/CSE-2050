from Milestones.linked_list import LinkedList
class OrderedQueue():
    def __init__(self):
        self.linkedlist = LinkedList()
    def enqueue(self, item):
        self.linkedlist.add_last(item)
    def dequeue(self):
        t = self.linkedlist.get_first()
        self.linkedlist.remove_first()
        return t
    def peek(self):
        return self.linkedlist.get_first()
    def is_empty(self):
        if self.linkedlist.size()==0:
            return True
        else:
            return False
    def size(self):
        return self.linkedlist.size()