# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        """
        :type root: TreeNode
        :type p: TreeNode
        :type q: TreeNode
        :rtype: TreeNode
        """
        self.tar = root
        self.tar_n = 0
        self.cur = root

        def bfs(root, p, q):
            if root == None:
                return False
            if root == p or root == q:
                self.tar_n += 1
                self.cur = root
                return True
            isLeft = bfs(root.left, p, q)
            if self.cur==2:
                return
            isRight = bfs(root.right, p, q)
            if isLeft and isRight:
                self.tar = root
                return
            if isLeft or isRight:
                return True
            return False

        bfs(root, p, q)
        if self.tar_n == 1:
            return self.cur
        return self.tar
