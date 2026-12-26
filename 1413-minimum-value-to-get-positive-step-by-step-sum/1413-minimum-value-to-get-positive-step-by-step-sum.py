class Solution:
    def minStartValue(self, nums: List[int]) -> int:
        s = 0
        mini = 0

        for i in nums:
            s += i
            mini = min(mini, s)

        return 1 - mini