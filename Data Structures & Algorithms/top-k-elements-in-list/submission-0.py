class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        group = {}

        for num in nums:
            if num in group:
                group[num]+=1
            else:
                group[num]=1
        pairs=group.items()
        sorted_pairs=sorted(pairs,key=lambda x:x[1],reverse=True)

        final_keys=[val for (val,key) in sorted_pairs[:k]]
        return final_keys