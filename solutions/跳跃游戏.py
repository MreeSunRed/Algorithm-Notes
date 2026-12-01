class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        dp = [False] * len(nums)
        dp[0] = True
        list_true = [0]
        for i in range(1, len(dp)):
            for j in list_true[::-1]:
                if i - j <= nums[j]:
                    list_true.append(i)
                    dp[i] = True
                    break
        return dp[-1]
