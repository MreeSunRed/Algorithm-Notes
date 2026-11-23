from collections import defaultdict


class Solution(object):
    def pathSum(self, root, targetSum):
        # prefix[s] 表示从根到"当前节点之前"这条路径上，
        # 前缀和 s 出现的次数
        prefix = defaultdict(int)
        prefix[0] = 1  # 空前缀，允许"从根开始的路径"直接被统计

        def dfs(node, cur_sum):
            if not node:
                return 0

            cur_sum += node.val

            # 以 node 结尾、和为 targetSum 的路径数
            ans = prefix[cur_sum - targetSum]

            # 把当前前缀和加入表，供子树使用
            prefix[cur_sum] += 1

            ans += dfs(node.left, cur_sum)
            ans += dfs(node.right, cur_sum)

            # 回溯：撤销本节点的前缀和，保证表只反映当前路径
            prefix[cur_sum] -= 1

            return ans

        return dfs(root, 0)
