class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        mini=float('inf')
        res=[]
        for i in range(len(list1)):
            for j in range(len(list2)):
                if list1[i]==list2[j]:
                    sum=i+j
                    if sum<mini:
                        mini=sum
                        res=[list1[i]]
                    elif sum==mini:
                        res.append(list1[i])
        return res