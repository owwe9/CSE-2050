class BSTNode():
    '''Stores product prices in BST order'''
    def __init__(self, key, value):
        '''Creates BST node with key of price, value of a list of items at the price, left child, right child, and subtree weight'''
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.weight = 1
    def get(self, key):
        '''Uses BST ordering to find the key, raises KeyError when key isn't present'''
        if self.key == key:
            return self
        if self.key > key:
            if self.left:
                return self.left.get(key)
        if self.key < key:
            if self.right:
                return self.right.get(key)
        raise KeyError()
    def put(self, key, value, parent = None):
        '''Inserts price key and product list, if price exists it adds the products to the existing list. Updates subtree weights and rotates when necessary(If one child subtree is at least 4x heavier than the other). Returns updated subtree root.'''
        if self.key == key:
            self.value += value
        elif self.key > key:
            if self.left:
                self.left.put(key, value, parent = self)
            else:
                self.left = BSTNode(key, value)
        elif self.key < key:
                    if self.right:
                        self.right.put(key, value, parent = self)
                    else:
                        self.right = BSTNode(key, value)
        if self.left:
            lweight = self.left.weight
        else:
            lweight = 0
        if self.right:
            rweight = self.right.weight
        else:
            rweight = 0
        self.weight = lweight + rweight + 1
        if (max(lweight, rweight) + 1) / (min(lweight, rweight) + 1) >= 4:
            if lweight > rweight:
                return self.rotate_right(parent)
            else:
                return self.rotate_left(parent)
        return self
    def floor(self, key):
        '''Returns node with greatest key <= key, returns None if no floor exists'''
        if self.key == key:
            return self
        if self.key > key:
            if self.left:
                return self.left.floor(key)
            else:
                return None
        if self.key < key:
            if self.right:
                temp = self.right.floor(key)
                if temp:
                    return temp
                else:
                    return self
            else:
                return self
    def ceil(self, key):
        '''Returns node with smallest key >= key, returns None if no ceil exists'''
        if self.key == key:
            return self
        if self.key < key:
            if self.right:
                return self.right.ceil(key)
            else:
                return None
        if self.key > key:
            if self.left:
                temp = self.left.ceil(key)
                if temp:
                    return temp
                else:
                    return self
            else:
                return self
    def remove(self, key):
        '''Removes a key while preserting BST ordering. Updates subtree weights. Returns updated subtree root or None when subtree is empty'''
        if self.key == key:
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left
            swapnode = self.left.floor(key)
            self.key, swapnode.key = swapnode.key, self.key
            self.value, swapnode.value = swapnode.value, self.value
            self.left = self.left.remove(key)
        elif self.key > key and self.left:
            self.left = self.left.remove(key)
        elif self.key < key and self.right:
            self.right = self.right.remove(key)
        else:
            raise KeyError
        if self.left:
            lweight = self.left.weight
        else:
            lweight = 0
        if self.right:
            rweight = self.right.weight
        else:
            rweight = 0
        self.weight = lweight + rweight + 1
        return self
    def rotate_left(self, parent):
        '''Rotates the BST left when put() calls it. Reconnects rotated subree to parent when parent exists. Returns new subtree root.'''
        old, new = self, self.right
        old.right = new.left
        new.left = old
        if old.left:
            lweight = old.left.weight
        else:
            lweight = 0
        if old.right:
            rweight = old.right.weight
        else:
            rweight = 0
        old.weight = lweight + rweight + 1
        if new.left:
            lweight = new.left.weight
        else:
            lweight = 0
        if new.right:
            rweight = new.right.weight
        else:
            rweight = 0
        new.weight = lweight + rweight + 1
        if parent:
            left = self.key < parent.key
            if left:
                parent.left = new
            else:
                parent.right = new
        return new
    def rotate_right(self, parent):
        '''Rotates the BST right when put() calls it. Reconnects rotated subree to parent when parent exists. Returns new subtree root.'''
        old, new = self, self.left
        old.left = new.right
        new.right = old
        if old.left:
            lweight = old.left.weight
        else:
            lweight = 0
        if old.right:
            rweight = old.right.weight
        else:
            rweight = 0
        old.weight = lweight + rweight + 1
        if new.left:
            lweight = new.left.weight
        else:
            lweight = 0
        if new.right:
            rweight = new.right.weight
        else:
            rweight = 0
        new.weight = lweight + rweight + 1
        if parent:
            left = self.key < parent.key
            if left:
                parent.left = new
            else:
                parent.right = new
        return new