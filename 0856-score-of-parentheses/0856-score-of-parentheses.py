class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        stack=[]
        ans=0
        for i in range(len(s)):
            while stack and stack[-1]=="(" and s[i]==")":
                stack.pop()
             
                if s[i-1]=="(":
                    ans+=2**len(stack)
                break
            else:
                stack.append(s[i])
            
    
        return ans


        