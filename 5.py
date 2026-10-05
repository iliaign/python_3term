class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        T = [0]*n
        T[0] = nums[0]
        for i in range(1,n):
            T[i] = max(nums[i], T[i-1]+nums[i])
        return max(T)