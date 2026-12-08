class ContainerWithMostWater:
    def maxArea(self, height):
        left = 0
        right = len(height) - 1
        best = 0
        while left < right:
            area = min(height[left], height[right]) * (right - left)   # shorter wall × distance
            best = max(best, area)
            if height[left] < height[right]:
                left += 1        # move the shorter wall
            else:
                right -= 1
        return best