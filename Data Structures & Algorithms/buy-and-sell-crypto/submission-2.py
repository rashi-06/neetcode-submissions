class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        minP = prices[0]
        for i,p in enumerate(prices):
            minP = min(minP , prices[i])
            maxP = max(maxP , prices[i]- minP)
        return maxP