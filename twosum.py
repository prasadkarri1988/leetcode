from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}
        for i, num in enumerate(nums):
            if target - num in store:
                return [store[target - num], i]
            else:
                store[num] = i


s = Solution()
print(s.twoSum([3, 2, 4], 6))
