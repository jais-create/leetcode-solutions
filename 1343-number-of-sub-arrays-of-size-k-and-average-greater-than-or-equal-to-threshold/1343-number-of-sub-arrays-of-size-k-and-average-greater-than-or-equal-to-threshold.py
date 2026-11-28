class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        ans=0
        sum=0
        for i in range(k):
            sum+=arr[i]
        if sum/k>=threshold:
            ans+=1
        for i in range(1,len(arr)-k+1):
            sum=sum-arr[i-1]+arr[k+i-1]
            if sum/k>=threshold:
                ans+=1
        return ans


        