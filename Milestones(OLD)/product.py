class Product():
    '''Object for products, has name, id, and price'''
    def __init__(self, product_id:str, name:str, price:float):
        '''Initializes the product values using inputs'''
        self.product_id = product_id
        self.name = name
        self.price = price
    def get_id(self):
        '''Returns the product id(str)'''
        return(self.product_id)
    def get_name(self):
        '''Returns the product name(str)'''
        return(self.name)
    def get_price(self):
        '''Returns the products price(float)'''
        return(self.price)