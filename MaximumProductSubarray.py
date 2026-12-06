class Solution:
    def maxProduct(self, nums):
        cur_max = nums[0]
        cur_min = nums[0]
        best = nums[0]
        for i in range(1, len(nums)):
            n = nums[i]
            candidates = (n, cur_max * n, cur_min * n)   # the three candidates
            cur_max = max(candidates)
            cur_min = min(candidates)
            best = max(best, cur_max)
        return best