class Cashier(object):

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.price_map = {prod: price for prod, price in zip(products, prices)}

    def getBill(self, product, amount):
        self.customer_count += 1
        total = 0.0
        
        for prod, amt in zip(product, amount):
            total += self.price_map[prod] * amt
            
        if self.customer_count % self.n == 0:
            total *= (100 - self.discount) / 100.0
            
        return total
