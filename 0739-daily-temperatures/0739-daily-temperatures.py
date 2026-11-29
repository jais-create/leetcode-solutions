class Solution:
    def dailyTemperatures(self, temp: list[int]) -> list[int]:
        answer=[0]*(len(temp))
        stack=[]
        for i in range(len(temp)):
            while stack and temp[i]>temp[stack[-1]]:
                popp=stack.pop()
                answer[popp]=(i-popp)
           
            stack.append(i)
        return answer

            
        