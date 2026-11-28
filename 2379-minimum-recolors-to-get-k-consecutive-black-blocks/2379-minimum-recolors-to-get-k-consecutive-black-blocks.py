class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        minn=9999999
        op=0
        for i in range(k):
            if blocks[i]=="W":
                op+=1
            minn=op
        for i in range(1,len(blocks)-k+1):
            if blocks[i-1]=="W":
                op-=1
            if blocks[i+k-1]=="W":
                op+=1
            minn=min(minn,op)
        return minn


        