class MaximumSubarray:
    def maxSubArray(self, nums):
        current = nums[0]
        best = nums[0]
        for i in range(1, len(nums)):
            current = max(nums[i], current + nums[i])   # start fresh, or keep adding
            best = max(best, current)                   # remember the biggest
        return best