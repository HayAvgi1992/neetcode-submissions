class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        profit = 0

        for right in range(left, len(prices)):
            buy = prices[left]
            sell = prices[right]

            if buy > sell:
                left = right

            if buy < sell:
                profit = max(profit, sell - buy)        

        return profit