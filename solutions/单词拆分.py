class Solution(object):
    def wordBreak(self, s, wordDict):
        """
        :type s: str
        :type wordDict: List[str]
        :rtype: bool
        """
        word_hash = set(wordDict)
        memo = {}

        def dp(right):
            if right == len(s):
                return True
            if right in memo:
                return memo[right]
            left = right
            for cur_right in range(left + 1, len(s) + 1):
                if s[left:cur_right] in word_hash:
                    if dp(cur_right):
                        return True
            memo[left] = False
            return False

        return dp(0)
