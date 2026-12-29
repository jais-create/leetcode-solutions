class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        answer=prices.copy()
        stack=[]
        for i in range(len(prices)):
            while stack and prices[i]<=prices[stack[-1]]:
                ind=stack.pop()
                answer[ind]=answer[ind]-answer[i]
            stack.append(i)
        return answer