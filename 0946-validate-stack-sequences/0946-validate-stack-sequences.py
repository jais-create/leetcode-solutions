class Solution:
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:
        stack=[]
        j=0
        for i in range(len(pushed)):
            stack.append(pushed[i])
            while stack and stack[-1]==popped[j]:
                    stack.pop()
                    j+=1
        if len(stack)==0:
            return True
        else:
            return False
        