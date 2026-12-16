class Solution:
    def trap(self, heights: List[int]) -> int:
        if not heights:
            return 0
        l , r = 0,len(heights) -1
        lm = heights[l]
        rm = heights[r]
        res = 0
        while l < r:
            if lm < rm:
                l += 1
                lm = max(lm,heights[l])
                res += lm - heights[l]
            else:
                r -= 1
                rm = max(rm,heights[r])
                res += rm - heights[r]
        return res
        