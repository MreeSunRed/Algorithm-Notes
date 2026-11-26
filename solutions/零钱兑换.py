class Solution(object):
    def coinChange(self, coins, amount):
        """
        :type coins: List[int]
        :type amount: int
        :rtype: int
        """
        if coins == []:
            return -1
        if amount == 0:
            return 0
        dp = [0] * (amount + 1)
        for i in range(1, amount + 1):
            amount_min = 999999
            for j in coins:
                if i - j < 0:
                    continue
                if i - j == 0:
                    amount_min = 999999
                    dp[i] = 1
                    break
                amount_min = (
                    min(amount_min, dp[i - j]) if dp[i - j] != 0 else amount_min
                )
            if amount_min != 999999:
                dp[i] = amount_min + 1
        if dp[amount] == 0:
            return -1
        return dp[amount]
