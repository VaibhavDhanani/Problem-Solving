class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = {key:val for key,val in zip(products,prices)}
        self.count = 0
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        total = 0
        for k,v in zip(product,amount):
            total += self.price_map[k]*v

        self.count+=1

        if self.count == self.n:
            self.count = 0
            return total *(100-self.discount)/100
        
        return total
            


        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)