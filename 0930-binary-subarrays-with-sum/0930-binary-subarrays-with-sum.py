class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        freq = {0: 1}
        prefix = 0
        count = 0

        for num in nums:

            prefix += num

            count += freq.get(prefix - goal, 0)

            freq[prefix] = freq.get(prefix, 0) + 1

        return count