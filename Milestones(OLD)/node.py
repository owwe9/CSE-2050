class Node():
    '''Object that packages data with a link and is used by the LinkedList object type'''
    def __init__(self, data, next=None):
        '''Initializes the Node with the input data and possibly a link'''
        self.data = data
        self.next = next
    def __repr__(self):
        '''Returns a str that shows the node's data'''
        return f"Node({self.data})"