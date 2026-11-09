from cart import ShoppingCart
class Customer():
    '''Constructs object to represent customer in store'''
    def __init__(self, costomer_id:str, name:str):
        '''Initializes id, name, and cart values for the customer'''
        self.costomer_id = costomer_id
        self.name = name
        self.shoppingCart = ShoppingCart()
    def get_id(self):
        '''Returns the id of the customer(str)'''
        return(self.costomer_id)
    def get_name(self):
        '''Returns name of customer(str)'''
        return(self.name)
    def get_cart(self):
        '''Returns shopping cart object of the customer'''
        return(self.shoppingCart)