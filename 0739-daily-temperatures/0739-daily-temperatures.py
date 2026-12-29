class Solution:
    def dailyTemperatures(self, temp: list[int]) -> list[int]:
        answer=[0]*(len(temp))
        stack=[]
        for i in range(len(temp)):
            while stack and temp[stack[-1]]<temp[i]:
                ind=stack.pop()
                answer[ind]=i-ind
           
            stack.append(i)
        return answer


            
        