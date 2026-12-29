class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        opn="{[("
        clos="}])"
        if s[0] in clos:
            return False
        for i in range(len(s)):
            if s[i] in opn:
                stack.append(s[i])
            elif stack and s[i] in clos and s[i]==")" and stack[-1]=="(":
                stack.pop()
            elif stack and s[i] in clos and s[i]=="]" and stack[-1]=="[":
                stack.pop()
            elif stack and s[i] in clos and s[i]=="}" and stack[-1]=="{":
                stack.pop()
            else:
                return False
        if len(stack)==0:
            return True
        else:
            return False


        