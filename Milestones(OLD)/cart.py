from product import Product
class ShoppingCart():
    '''Class used to constuct objects to act as shopping carts, to store items'''
    def __init__(self):
        '''Initializes the list of items'''
        self.items = []
    def add_product(self, product:Product):
        '''Adds a product object to the items list'''
        self.items.append(product)
    def remove_product(self, product_id: str):
        '''Removes a prodect from the items list by matching the id while going through the list'''
        for product in self.items:
            if product.get_id() == product_id:
                self.items.remove(product)
                return(True)
        return(False)
    def get_items(self):
        '''Returns the list of items'''
        return(self.items)
    def calculate_total(self):
        '''Calculates the total price of all the products in the cart'''
        total = 0.0
        for product in self.items:
            total+=product.get_price()
        return(total)
    def is_empty(self):
        '''Returns boolean value based off if the list of items is empty or not'''
        if self.items == []:
            return(True)
        else:
            return(False)
    def clear(self):
        '''Clears the list of items, used for when orders are made'''
        self.items = []