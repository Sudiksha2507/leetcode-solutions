class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p)>len(s):
            return []
        a=[0]*26
        b=[0]*26
        for i in range(len(p)):
            a[ord(p[i])-ord('a')]+=1
            b[ord(s[i])-ord('a')]+=1
        result=[]
        if a==b:
            result.append(0)
        for i in range(len(p),len(s)):
            b[ord(s[i])-ord('a')]+=1
            b[ord(s[i-len(p)])-ord('a')]-=1
            if a==b:
                result.append(i-len(p)+1)
        return result