from linked_list import LinkedList
class Stack():
    '''Object type used by store that tracks the processed orders'''
    def __init__(self):
        '''Uses a linked list to make stack function'''
        self.linkedlist = LinkedList()
    def push(self, item):
        '''Puts the item input to the top of the stack'''
        self.linkedlist.add_first(item)
    def pop(self):
        '''Removes the item from the top of the stack and returns it'''
        if self.linkedlist.size()==0:
            return None
        t = self.linkedlist.get_first()
        self.linkedlist.remove_first()
        return t
    def peek(self):
        '''Returns the item at the top of the stack'''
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