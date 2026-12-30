class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        dic={}
        for num in nums2:
            while stack and num>stack[-1]:
                dic[stack.pop()]=num
            stack.append(num)
        result=[]
        for num in nums1:
            result.append(dic.get(num,-1))
        return result