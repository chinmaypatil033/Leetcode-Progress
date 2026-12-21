class Solution(object):
    def maxProfit(self, prices):
        minprices = prices[0]
        maxprofit = 0
        n = len(prices)

        for i in range(1, n):
            if prices[i] < minprices:
                minprices = prices[i]
            else:
                profit = prices[i] - minprices
                maxprofit = max(maxprofit, profit)
        return maxprofit
     
    
        