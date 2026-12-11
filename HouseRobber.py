class Solution:
    def rob(self, nums):
        first, second = 0, 0          # best 2 back, best 1 back
        for money in nums:
            best = max(money + first, second)   # rob or skip
            first = second                      # shift
            second = best
        return second