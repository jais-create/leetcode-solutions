class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        op="+-*/"
        stack=[]
        for i in range(len(tokens)):
            if tokens[i] in op:
                b=stack.pop()
                a=stack.pop()
                if tokens[i]=="+":
                    t=a+b
                    stack.append(t)
                if tokens[i]=="-":
                    t=a-b
                    stack.append(t)
                if tokens[i]=="*":
                    t=a*b
                    stack.append(t)
                if tokens[i]=="/":
                    t=a/b
                    stack.append(int(t))
            else:
                stack.append(int(tokens[i]))
        return stack[-1]

    