from linked_list import LinkedList
class OrderedQueue():
    '''Queue type object used by Store object to keep track of queued orders'''
    def __init__(self):
        '''Creates a linked list to use to have the fuctionality of a queue'''
        self.linkedlist = LinkedList()
    def enqueue(self, item):
        '''Adds the input item to the end of the linked list'''
        self.linkedlist.add_last(item)
    def dequeue(self):
        '''Removes the first item from the linked list and returns it'''
        if self.linkedlist.size() > 0:
            t = self.linkedlist.get_first()
            self.linkedlist.remove_first()
            return t
        else:
            return None
    def peek(self):
        '''Returns the first item in the linked list'''
        return self.linkedlist.get_first()
    def is_empty(self):
        '''Returns a boolean value based on if the linked list is empty or not'''
        if self.linkedlist.size()==0:
            return True
        else:
            return False
    def size(self):
        '''Returns the length of the linked list'''
        return self.linkedlist.size()