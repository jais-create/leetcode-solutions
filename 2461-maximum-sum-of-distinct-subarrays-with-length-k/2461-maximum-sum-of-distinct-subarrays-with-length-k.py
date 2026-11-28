class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        maxx=0
        sum=0
        freq={}
        for i in range(k):
            if nums[i] in freq:
                freq[nums[i]]+=1
            else:
                freq[nums[i]]=1
            sum+=nums[i]
            if len(freq)==k:
                maxx=sum
        for i in range(1,len(nums)-k+1):
            sum+=nums[i+k-1]-nums[i-1]
            if nums[i+k-1] in freq:
                freq[nums[i+k-1]]+=1
            else:
                freq[nums[i+k-1]]=1
            if nums[i-1] in freq:
                freq[nums[i-1]] -= 1
                if freq[nums[i-1]]==0:
                    del freq[nums[i-1]]
            if len(freq)==k:
                maxx=max(maxx,sum)
        return maxx
            


        
             
        