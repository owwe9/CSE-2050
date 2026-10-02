from cart import ShoppingCart
class Customer():
    def __init__(self, costomer_id:str, name:str):
        self.costomer_id = costomer_id
        self.name = name
        self.shoppingCart = ShoppingCart()
    def get_id(self):
        return(self.costomer_id)
    def get_name(self):
        return(self.name)
    def get_cart(self):
        return(self.shoppingCart)