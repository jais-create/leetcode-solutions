class StockSpanner:

    def __init__(self):
        self.prices = []
        self.stack = []

    def next(self, price: int) -> int:
        i = len(self.prices)
        self.prices.append(price)

        while self.stack and self.prices[self.stack[-1]] <= price:
            self.stack.pop()

        if len(self.stack) == 0:
            span = i + 1
        else:
            span = i - self.stack[-1]

        self.stack.append(i)
        return span
                


        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)