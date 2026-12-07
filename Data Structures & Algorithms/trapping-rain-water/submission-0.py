class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        water = [0] * n
        leftMax = [0] * n
        rightMax = [0] * n
        for i in range(n-1):
            leftMax[i+1] = max(leftMax[i], height[i])
        for i in range(n-1, 0, -1):
            rightMax[i-1] = max(rightMax[i], height[i])
        for i in range(n):
            water[i] = min(leftMax[i], rightMax[i]) - height[i]
        
        ans = 0
        for i in range(n):
            if water[i] > 0:
                ans = ans + water[i]
        
        return ans