class Solution:
    def calPoints(self, ops: list[str]) -> int:
        stack=[]
        op="+DC"
        sum=0
        for i in range(len(ops)):
            if ops[i] in op:
                if ops[i]=="+":
                    stack.append(stack[-1]+stack[-2])
                elif ops[i]=="D":
                    stack.append(stack[-1]*2)
                elif ops[i]=="C":
                    stack.pop()
            else:stack.append(int(ops[i]))
        for i in range(len(stack)):
            sum+=stack[i]
        return sum

