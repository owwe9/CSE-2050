class BSTNode():
    '''Stores product prices in BST order'''
    def __init__(self, key, value):
        '''Creates BST node with key of price, value of a list of items at the price, left child, right child, and subtree weight'''

    def get(self, key):
        '''Uses BST ordering to find the key, raises KeyError when key isn't present'''

    def put(self, key, value):
        '''Inserts price key and product list, if price exists it adds the products to the existing list. Updates subtree weights and rotates when necessary(If one child subtree is at least 4x heavier than the other). Returns updated subtree root.'''

    def floor(self, key):
        '''Returns node with greatest key <= key, returns None if no floor exists'''

    def ceil(self, key):
        '''Returns node with smallest key >= key, returns None if no ceil exists'''

    def remove(self, key):
        '''Removes a key while preserting BST ordering. Updates subtree weights. Returns updated subtree root or None when subtree is empty'''

    def rotate_left(self, parent):
        '''Rotates the BST left when put() calls it. Reconnects rotated subree to parent when parent exists. Returns new subtree root.'''

    def rotate_right(self, parent):
        '''Rotates the BST right when put() calls it. Reconnects rotated subree to parent when parent exists. Returns new subtree root.'''
        