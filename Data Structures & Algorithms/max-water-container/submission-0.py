class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left = 0
        right = n-1

        result = 0
        while left < right:
            height = min(heights[left], heights[right])
            distance = right - left
            capacity = height * distance
            result = max(capacity, result)

            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        
        return result
        