class MinStack:
    def __init__(self):
        self.stack=[]
        self.minstack=[]
    def push(self, value: int) -> None:
        self.stack.append(value)
        if len(self.minstack)==0:
            self.minstack.append(value)
        else:
            self.minstack.append(min(value,self.minstack[-1]))
            return
    def pop(self) -> None:
        self.stack.pop()
        return self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]



# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()