class Solution:
    def minCostClimbingStairs(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        dp = [0] * n
        dp[0] = nums[0]
        dp[1] = nums[1]
        for i in range(2,n):
            dp[i] = nums[i] + min(dp[i-1], dp[i-2])
        # print(dp)
        return min(dp[n-1], dp[n-2])