class Solution:
    def calPoints(self, ops: list[str]) -> int:
        op="+DC"
        stack=[]
        sum=0
        for i in range(len(ops)):
            if ops[i] in op:
                if ops[i]=="D":
                    temp=int(stack[-1])*2
                    stack.append(temp)
                elif ops[i]=="+":
                    temp=int(stack[-1])+int(stack[-2])
                    stack.append(temp)
                elif ops[i]=="C":
                    stack.pop()
            else:
                stack.append(int(ops[i]))
        for i in range(len(stack)):
            sum+=stack[i]
        return sum