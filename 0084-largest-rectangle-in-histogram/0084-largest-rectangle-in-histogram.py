class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack=[]
        maxarea=0
        n=len(heights)
        for i in range(n+1):
            while stack and (n==i or heights[stack[-1]]>heights[i]):
                h=heights[stack.pop()]
                if len(stack)==0:
                    width=i
                else:
                    width=i-stack[-1]-1
                area=h*width
                maxarea=max(maxarea,area)
            if n>i:
                stack.append(i)
        return maxarea