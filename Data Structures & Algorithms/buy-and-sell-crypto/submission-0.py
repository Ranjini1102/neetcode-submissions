class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        m = prices[0]
        for sell in prices:
            maxP = max(maxP,sell-m)
            m = min(m,sell)
        return maxP
        