class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy,sell = 0,1
        max = 0
        while sell < len(prices):
            profit = prices[sell] - prices[buy]
            if profit > max:
                max = profit
            if prices[sell] < prices[buy]:
                buy = sell
            sell += 1
        return max

        