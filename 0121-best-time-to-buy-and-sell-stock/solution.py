class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        least=float('inf')
        highest=0
        for price in prices:
            if price < least:
                least = price
            elif price-least > highest:
                highest = price-least
        return highest
