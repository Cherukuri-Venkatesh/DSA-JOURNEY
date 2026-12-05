class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minprice=prices[0]
        maxprofit=0
        for i in range(1,len(prices)):
            if prices[i]<minprice:
                minprice=prices[i]
            profit=prices[i]-minprice
            if profit>maxprofit:
                maxprofit=profit
        return maxprofit

        