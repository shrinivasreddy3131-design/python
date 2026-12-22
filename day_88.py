
class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        prefixNums = [0] * (n + 1)
        prefixCost = [0] * (n + 1)

        for i in range(n):
            prefixNums[i + 1] = prefixNums[i] + nums[i]
            prefixCost[i + 1] = prefixCost[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                current = (
                    dp[j]
                    + prefixNums[i] * (prefixCost[i] - prefixCost[j])
                    + k * (prefixCost[n] - prefixCost[j])
                )

                dp[i] = min(dp[i], current)

        return dp[n]
