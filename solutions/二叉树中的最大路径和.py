# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution(object):
    def maxPathSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.sum_max = -100000

        def dp(root):
            if root is None:
                return 0
            left = max(dp(root.left), 0)
            right = max(dp(root.right), 0)
            self.sum_max = max(self.sum_max, root.val + left + right)
            return max(left, right) + root.val

        dp(root)
        return self.sum_max
