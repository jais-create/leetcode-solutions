class Solution:
    def asteroidCollision(self, ast: list[int]) -> list[int]:
        stack=[]
        for i in range(len(ast)):
            while stack and stack[-1]>0 and ast[i]<0:
                if stack and abs(ast[i])==abs(stack[-1]):
                    stack.pop()
                    break
                elif stack and  abs(ast[i])>abs(stack[-1]):
                    stack.pop()
                else:
                    break
            else:
                stack.append(ast[i])
               
        return stack
            


        