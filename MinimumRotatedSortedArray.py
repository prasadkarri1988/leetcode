class Solution:
    def findMin(self, nums):
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1      # minimum is to the right of mid
            else:
                right = mid         # minimum is mid or to its left
        return nums[left]