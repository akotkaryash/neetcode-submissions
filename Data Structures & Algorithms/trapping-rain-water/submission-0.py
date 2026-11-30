class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left = [0] * n
        right = []

        max_height = 0
        for h in height:
            max_height = max(max_height, h)
            right.append(max_height)
        
        max_height = 0
        for i in range(n-1, -1, -1):
            h = height[i]
            max_height = max(max_height, h)
            left[i] = max_height
        
        result = 0

        for i in range(n):
            result += (min(left[i], right[i]) - height[i])
        
        return result
