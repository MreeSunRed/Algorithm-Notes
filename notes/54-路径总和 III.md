# 路径总和 III (Path Sum III)

> LeetCode 437 · 难度：中等 · 标签：树、深度优先搜索、前缀和、哈希表

## 题目

给定一个二叉树的根节点 `root` 和一个整数 `targetSum`，求该二叉树里节点值之和等于 `targetSum` 的**路径**的数目。

**路径**不需要从根节点开始，也不需要在叶子节点结束，但是路径方向必须是**向下的**（只能从父节点到子节点）。

```
输入: root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8
输出: 3
解释: 和为 8 的路径有：
  5 → 3
  5 → 2 → 1
  -3 → 11
```

## 思路

### 暴力解

以每个节点为起点，向下 DFS 累加路径和，统计等于 `targetSum` 的路径：

- 每个节点都要向下遍历一次子树
- 时间 O(n²)（退化链表；平衡树为 O(n log n)）
- 空间 O(h)

能通过部分数据，但可以做到 O(n)。

### 前缀和 + 哈希表

这和 [560. 和为 K 的子数组](39-和为 K 的子数组.md) 是同一个套路，只是从数组换成了树。

设从根到当前节点的路径和为 `cur_sum`。对路径上任意祖先 `a`：

```
a 的子节点 → 当前节点 的路径和 = cur_sum - prefix_sum(a)
```

要找和为 `targetSum` 的路径，就等价于找**路径上某个前缀和等于 `cur_sum - targetSum` 的祖先**。

于是维护一个哈希表 `prefix`：

- 键：从根到当前路径上出现过的前缀和
- 值：该前缀和出现的次数

处理当前节点时：

1. `cur_sum += node.val`
2. 答案加上 `prefix[cur_sum - targetSum]`（有多少个祖先的前缀和满足条件）
3. 把 `cur_sum` 计入 `prefix`，供子树使用
4. 递归左右子树
5. **回溯**：`prefix[cur_sum] -= 1`

### 两个关键细节

**细节一：`prefix[0] = 1`**

空前缀的和为 0，出现一次。它的作用是让「从根节点开始、到某个节点结束」的路径也能被统计到 —— 否则这类路径永远找不到对应祖先。

**细节二：回溯撤销**

前缀和表必须只反映**当前根到节点的路径**。访问完一个节点的左右子树后，要把它的前缀和从表里减掉，否则兄弟子树会把不属于自己的祖先路径也算进去，得到错误答案。

本仓库的代码正是这个结构：

```python
ans = prefix[cur_sum - targetSum]   # 先查（不含当前节点自己）
prefix[cur_sum] += 1                # 再加入当前前缀
ans += dfs(left) + dfs(right)
prefix[cur_sum] -= 1                # 回溯
```

**为什么先查再加？** 如果先加入 `cur_sum`，当 `targetSum == 0` 时，`cur_sum - targetSum == cur_sum`，会把「当前节点到当前节点」的空路径也算进去。先查可以保证只匹配**祖先**前缀。

## 复杂度

- **时间 O(n)**：每个节点访问一次，哈希表操作均摊 O(1)
- **空间 O(h)**：递归栈深度为树高；`prefix` 最多保存当前路径上的 O(h) 个前缀和

`h` 为树高：平衡树 O(log n)，退化链表 O(n)。注意路径数量本身可能达到 O(n²)，但本算法只是**计数**，不需要枚举每条路径。

## 代码

```python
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
```

## 易错点

- **忘记回溯**：`prefix[cur_sum] -= 1` 必须写。否则左子树的前缀和会残留到右子树，产生大量错误路径。
- **忘记 `prefix[0] = 1`**：会漏掉所有从根节点开始的路径。可以用 `[1]` 这种根节点就是目标的用例自查。
- **先加当前前缀再查询**：`targetSum == 0` 时会把空路径算进去（例如值为 0 的节点）；顺序必须是**先查后加**。
- **哈希表只存「是否出现」**：前缀和可能重复（尤其含负数或 0），必须存**出现次数**。
- **把路径当成任意两个节点之间的路径**：题目要求路径**向下**（父 → 子），不能从子节点回到祖先，也不能跨两棵子树。
- **用滑动窗口**：节点值可能为负，窗口和的单调性不成立；本题必须用前缀和。
- **`prefix` 是全局字典而非按路径**：递归进去时加入、回来时撤销，才能保证它只表示当前路径；不能一次性预处理整棵树。
- **空树**：返回 0；代码中 `dfs(None, 0)` 直接返回 0。
- **单节点**：值等于 `targetSum` 返回 1，否则 0。
- **整数范围**：Python 无溢出；其他语言注意前缀和可能超过 32 位。

## 边界测试

| 输入 | 输出 | 说明 |
|------|:----:|------|
| `[10,5,-3,3,2,null,11,3,-2,null,1], target=8` | `3` | 经典用例，路径不必从根开始 |
| `[5,4,8,11,null,13,4,7,2,null,null,5,1], target=22` | `3` | 另一组经典用例 |
| `[]` | `0` | 空树 |
| `[1], target=1` | `1` | 单节点命中 |
| `[1], target=0` | `0` | 单节点不命中 |
| `[1,-1,0], target=0` | `2` | 命中 `[1,-1]` 和 `[0]`；`[1,-1,0]` 不是向下路径 |
| `[0,1,1], target=1` | `4` | 多个 0/重复值 |
| `[-3], target=-3` | `1` | 负目标值 |

## 相关题目

- [112. 路径总和](https://leetcode.cn/problems/path-sum/) —— 判断是否存在「根到叶子」的路径和
- [113. 路径总和 II](https://leetcode.cn/problems/path-sum-ii/) —— 返回所有根到叶子的路径
- [124. 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum/) —— 路径可以是任意「倒 V」形，用后序 DP
- [560. 和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/) —— 数组上的同款前缀和计数
- [508. 出现次数最多的子树元素和](https://leetcode.cn/problems/most-frequent-subtree-sum/) —— 子树和统计
- [666. 路径总和 IV](https://leetcode.cn/problems/path-sum-iv/) —— 用编码表示的树，按路径求和
