class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        res=set()
        nums.sort()

        for i in range(n-2):
            s=set()
            for j in range(i+1,n):
                target=-(nums[i]+nums[j])
                if target in s:
                    res.add((nums[i],target,nums[j]))
                s.add(nums[j])
        return [list(t) for t in res]