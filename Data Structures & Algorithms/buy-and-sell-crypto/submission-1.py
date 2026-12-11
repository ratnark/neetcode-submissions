class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]   # lowest price seen so far (best day to have bought)
        max_profit = 0          # best profit found so far

        for price in prices:
            if price < min_price:
                min_price = price              # found a cheaper day to buy
            elif price - min_price > max_profit:
                max_profit = price - min_price # selling today beats the best so far

        return max_profit