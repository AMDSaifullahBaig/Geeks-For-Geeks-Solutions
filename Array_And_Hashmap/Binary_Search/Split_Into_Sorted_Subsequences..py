class Solution:
    def minDecreasingSub(self, arr):
        groups=[]
        for i in arr:
            idx=bisect_right(groups,i)
            if idx==len(groups):
                groups.append(i)
            else:
                groups[idx]=i
        return len(groups)