class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window=sum(nums[:k])
        maxs=window
        for i in range(k,len(nums)):
            window+=nums[i]-nums[i-k]
            maxs=max(maxs,window)
        return maxs/k
