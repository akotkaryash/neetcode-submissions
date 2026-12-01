class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0
        min_price = prices[0]

        for p in prices:
            min_price = min(min_price, p)
            result = max(result, p-min_price)
        
        return result