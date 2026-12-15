class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count=0
        maximum=0
        for x in nums:
            if x==1:
                count+=1
                maximum=max(count,maximum)
            else:
                count=0
        return maximum