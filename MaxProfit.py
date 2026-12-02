from typing import List


class MaxProfit:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0  # buy day
        max_profit = 0

        for right in range(1, len(prices)):  # sell day
            if prices[right] < prices[left]:
                left = right  # found a cheaper day to buy
            else:
                max_profit = max(max_profit, prices[right] - prices[left])

        return max_profit

s = MaxProfit()
print(s.maxProfit([7,1,5,3,6,4]))