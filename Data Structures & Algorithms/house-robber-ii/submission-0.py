class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        def helper(arr):
            n = len(arr)
            if n == 1: return arr[0]
            dp = [0] * (n + 1)

            dp[0] = arr[0]
            dp[1] = max(arr[1],dp[0])
            for i in range(2,n):
                dp[i] = max(dp[i - 1],arr[i] + dp[i - 2])

            return dp[n - 1]

        if len(nums) == 1: return nums[0]
        case1 = helper(nums[0:n - 1])
        case2 = helper(nums[1:n])


        return max(case1,case2)

            