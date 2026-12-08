class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        stack=[]
        for i in range(len(s)):
            while stack and stack[-1]=="(" and s[i]==")":
                stack.pop()
                break
            else:
                stack.append(s[i])
        return len(stack)
            
        