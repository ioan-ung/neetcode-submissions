class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if(len(nums) in [0,1]):
            return len(nums)
        unique_nums=sorted(set(nums))
        last,n = unique_nums[0] - 1,len(unique_nums)
        nr,maxi=0,0

        for i in range(n):
            if(unique_nums[i]==last+1):
                nr+=1
            else:
                maxi=max(maxi,nr)
                nr=1
            last=unique_nums[i]
        maxi=max(maxi,nr)
        return maxi