class Cashier:
    
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.rei = n
        self.n = n
        self.d = discount
        self.dic = {}
        for i in range(len(products)):
            self.dic[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.n -= 1
        su = 0
        for i in range(len(product)):
            su += ((self.dic[product[i]])*amount[i])
        if(self.n == 0):
            self.n = self.rei
            su *= 1-(self.d/100)
        return su


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)1