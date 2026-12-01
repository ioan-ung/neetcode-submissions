class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        maxi=0

        while l<r:
            dist=r-l
            minHeight=min(heights[l],heights[r])

            water=dist*minHeight
            maxi=max(maxi,water)

            if(heights[l]<heights[r]):
                l+=1
            else:
                r-=1
        return maxi
            