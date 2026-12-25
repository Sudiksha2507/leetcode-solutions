class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        res = []

        for x in arr2:
            for num in arr1:
                if num == x:
                    res.append(num)

        remaining = []

        for num in arr1:
            if num not in arr2:
                remaining.append(num)

        return res + sorted(remaining)