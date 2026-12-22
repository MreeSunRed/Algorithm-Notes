class Solution:
    def longestValidParentheses(self, s: str) -> int:
        max_lenth = 0
        stack = [-1]
        for idx in range(0, len(s)):
            if s[idx] == "(":
                stack.append(idx)
            else:
                if stack[-1] == -1 or s[stack[-1]] == ")":
                    stack.append(idx)
                else:
                    stack.pop()
                    max_lenth = (
                        max(max_lenth, idx - stack[-1])
                        if stack[-1] != -1
                        else max(max_lenth, idx + 1)
                    )

        return max_lenth
