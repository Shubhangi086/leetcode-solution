class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        ans=[0]*len(prices)
        for i in range(len(prices)):
            rate=prices[i]
            for j in range(i+1,len(prices)):
                if prices[j]<=prices[i]:
                    rate=rate-prices[j]
                    break
            ans[i]=rate
        return ans