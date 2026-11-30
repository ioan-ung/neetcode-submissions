class Solution:
    @staticmethod
    def arrangeString(st):
        return "".join(sorted(st))
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grupuri=defaultdict(list)

        for st in strs:
            sortedStr=self.arrangeString(st)
            grupuri[sortedStr].append(st)

        return list(grupuri.values())