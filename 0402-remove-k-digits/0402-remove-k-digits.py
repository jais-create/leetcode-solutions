class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack=[]
        res=""
        for i in range(len(num)):
            while stack and int(stack[-1])>int(num[i]) and k:
                stack.pop()
                k-=1
            stack.append(num[i])
        while k and stack:
            stack.pop()
            k=k-1
        res = "".join(stack).lstrip("0")
        if res == "":
            return "0"
        else:
            return res