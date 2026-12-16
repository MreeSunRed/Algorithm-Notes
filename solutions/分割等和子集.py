class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        target = 0
        for num in nums:
            target += num
        if target % 2 != 0:
            return False
        target = target // 2
        dp = [False] * (target + 1)
        dp[0] = True
        for num in nums:
            if num > target:
                continue
            cur_dp = dp[:]
            for cur in range(0, len(cur_dp)):
                if cur_dp[cur] and cur + num <= target:
                    dp[cur + num] = True
            dp[num] = True
        return dp[target]
