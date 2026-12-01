class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chCount=set()
        n=len(s)
        if(n==0 or n==1):
            return n
        fast,slow,maxi=0,0,0

        for fast in range(n):
            if s[fast] not in chCount:
                chCount.add(s[fast])
            else:
                maxi=max(maxi,fast-slow)#fast e deja cu 1 in plus))
                while s[fast] in chCount:
                    chCount.remove(s[slow])
                    slow+=1
                chCount.add(s[fast])
        maxi=max(maxi,fast-slow+1)
        return maxi