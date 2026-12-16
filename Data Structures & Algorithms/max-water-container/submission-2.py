class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #start at start and end
        #compute area, update max area
        #if left > right, move right in
        #if right > left, move left in

        right = len(heights) - 1
        left = 0
        maxWater = 0

        while left < right:
            currArea = min(heights[left], heights[right]) * (right - left)
            maxWater = max(maxWater, currArea)

            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1

        return maxWater

        