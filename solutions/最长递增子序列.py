class Solution(object):
    def lengthOfLIS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        dp = [1] * len(nums)
        for i, v in enumerate(nums):
            cur_max = 0
            for j in range(0, i + 1):
                if nums[j] < v:
                    cur_max = max(cur_max, dp[j])
            dp[i] += cur_max
        res = dp[0]
        for i in dp:
            res = max(res, i)

        return res
