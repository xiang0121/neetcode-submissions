class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        forward = [1]
        backward = [1]
        n = len(nums)
        prod = 1
        for i in range(n):
            prod *= nums[i]
            forward.append(prod)
        prod = 1
        for i in range(n):
            prod *= nums[n-i-1]
            backward.append(prod)

        ans = []
        for i in range(n):
            ans.append(forward[i] * backward[n-i-1])
        return ans