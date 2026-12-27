class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = -1

        left = 0
        right = len(heights) - 1
        while left < right:
            distance = right - left
            min_wall = min(heights[right], heights[left])
            
            area = max(area, min_wall * distance)

            if (heights[left] <= heights[right]):
                left += 1
            elif (heights[left] > heights[right]):
                right -= 1
            
        return area