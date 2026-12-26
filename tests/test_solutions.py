# -*- coding: utf-8 -*-
"""Algorithm-Notes 测试用例。

零依赖，两种运行方式皆可：

    python tests/test_solutions.py
    python -m pytest tests/ -v
"""

import importlib.util
import os
import sys
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOLUTIONS_DIR = os.path.join(ROOT, "solutions")


def _load(module_name, filename):
    """按文件路径加载题解模块（文件名含中文，不能用普通 import）。"""
    path = os.path.join(SOLUTIONS_DIR, filename)
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ListNode(object):
    """与 LeetCode 定义一致的单链表节点。"""

    def __init__(self, x):
        self.val = x
        self.next = None


def make_list(values):
    """由 Python 列表构造单链表，返回头节点。"""
    head = tail = None
    for v in values:
        node = ListNode(v)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def append_to(head, node):
    """把 node 接到 head 所在链表的末尾。"""
    if head is None:
        return node
    cur = head
    while cur.next:
        cur = cur.next
    cur.next = node
    return head


def list_values(head):
    """把链表节点值摊平成 Python 列表，便于断言。"""
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


def level_order(root):
    """按 LeetCode 层序格式输出二叉树，去掉末尾的空位。"""
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            result.append(None)
            continue
        result.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while result and result[-1] is None:
        result.pop()
    return result


def make_cycle(values, pos):
    """按 pos 把链表尾接到指定下标，构造带环链表；pos < 0 表示无环。"""
    head = make_list(values)
    if pos < 0 or head is None:
        return head
    nodes = []
    cur = head
    while cur:
        nodes.append(cur)
        cur = cur.next
    nodes[-1].next = nodes[pos]
    return head


def normalize_groups(groups):
    """把分组结果归一化，忽略组间顺序与组内顺序。"""
    return sorted(sorted(group) for group in groups)


def normalize_triplets(triplets):
    """把三元组结果归一化，忽略组间顺序与组内顺序。"""
    return sorted(sorted(triplet) for triplet in triplets)


def node_at(head, index):
    """返回从 head 起第 index 个节点（0 基）。"""
    cur = head
    for _ in range(index):
        cur = cur.next
    return cur


def make_random_list(values, random_indices):
    """按值列表与 random 下标列表构造带 random 指针的链表。"""
    Node = _load("copy_random_list", "随机链表的复制.py").Node
    nodes = [Node(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    for i, j in enumerate(random_indices):
        if j is not None:
            nodes[i].random = nodes[j]
    return nodes[0] if nodes else None


def random_list_signature(head):
    """返回 (值序列, random 下标序列)，用于比较两条带 random 指针的链表。"""
    nodes = []
    cur = head
    while cur is not None:
        nodes.append(cur)
        cur = cur.next
    index = {id(node): i for i, node in enumerate(nodes)}
    values = [node.val for node in nodes]
    randoms = [index[id(node.random)] if node.random is not None else None
               for node in nodes]
    return values, randoms


def inorder_values(root):
    """返回二叉树的中序遍历值序列。"""
    if root is None:
        return []
    return inorder_values(root.left) + [root.val] + inorder_values(root.right)


def preorder_values(root):
    """返回二叉树的先序遍历值序列。"""
    if root is None:
        return []
    return [root.val] + preorder_values(root.left) + preorder_values(root.right)


def tree_find(root, value):
    """按值查找二叉树中的节点（测试用例保证节点值唯一）。"""
    if root is None:
        return None
    if root.val == value:
        return root
    return tree_find(root.left, value) or tree_find(root.right, value)


def flattened_values(root):
    """按 right 指针读取展开后的链表，同时校验每个节点的 left 为空。"""
    values = []
    cur = root
    while cur is not None:
        assert cur.left is None, "展开后 left 指针必须为空"
        values.append(cur.val)
        cur = cur.right
    return values


def tree_height(root):
    """返回二叉树的高度（按节点数计）。"""
    if root is None:
        return 0
    return 1 + max(tree_height(root.left), tree_height(root.right))


def is_balanced(root):
    """判断二叉树是否高度平衡。"""
    if root is None:
        return True
    return (abs(tree_height(root.left) - tree_height(root.right)) <= 1
            and is_balanced(root.left)
            and is_balanced(root.right))


class TreeNode(object):
    """与 LeetCode 定义一致的二叉树节点。"""

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def make_tree(values):
    """按 LeetCode 的层序数组（None 表示空位）构造二叉树，返回根节点。"""
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


# ---------------------------------------------------------------- 1. 两数之和

def test_two_sum_basic():
    Solution = _load("two_sum", "两数之和.py").Solution
    assert sorted(Solution().twoSum([2, 7, 11, 15], 9)) == [0, 1]


def test_two_sum_duplicate_values():
    """重复元素：不能返回同一个下标两次。"""
    Solution = _load("two_sum", "两数之和.py").Solution
    assert sorted(Solution().twoSum([3, 3], 6)) == [0, 1]


def test_two_sum_answer_at_end():
    """答案在末尾 —— 覆盖字典需要存下大量元素的分支。"""
    Solution = _load("two_sum", "两数之和.py").Solution
    assert sorted(Solution().twoSum([1, 2, 3, 4, 10], 14)) == [3, 4]


def test_two_sum_with_negative():
    Solution = _load("two_sum", "两数之和.py").Solution
    assert sorted(Solution().twoSum([-3, 4, 3, 90], 0)) == [0, 2]


# ------------------------------------------------------------ 2. 最大子数组和

def test_max_subarray_classic():
    Solution = _load("max_subarray", "最大子数组和.py").Solution
    assert Solution().maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_max_subarray_single():
    Solution = _load("max_subarray", "最大子数组和.py").Solution
    assert Solution().maxSubArray([1]) == 1


def test_max_subarray_all_negative():
    """全负数 —— 最容易被 maxnum 初始化成 0 坑掉的用例。"""
    Solution = _load("max_subarray", "最大子数组和.py").Solution
    assert Solution().maxSubArray([-2, -1, -3]) == -1
    assert Solution().maxSubArray([-5]) == -5


def test_max_subarray_whole_array():
    Solution = _load("max_subarray", "最大子数组和.py").Solution
    assert Solution().maxSubArray([5, 4, -1, 7, 8]) == 23


def test_max_subarray_single_positive():
    Solution = _load("max_subarray", "最大子数组和.py").Solution
    assert Solution().maxSubArray([-1, -2, 5, -1]) == 5


# -------------------------------------------------------------- 3. 相交链表

def test_intersection_exists():
    Solution = _load("intersection", "相交链表.py").Solution

    common = make_list([8, 4, 5])
    head_a = append_to(make_list([4, 1]), common)
    head_b = append_to(make_list([5, 6, 1]), common)

    assert Solution().getIntersectionNode(head_a, head_b) is common


def test_intersection_at_head():
    """其中一个链表的头就是交点。"""
    Solution = _load("intersection", "相交链表.py").Solution

    common = make_list([1, 2, 3])
    head_a = common
    head_b = append_to(make_list([9, 9]), common)

    assert Solution().getIntersectionNode(head_a, head_b) is common


def test_no_intersection():
    Solution = _load("intersection", "相交链表.py").Solution

    head_a = make_list([2, 6, 4])
    head_b = make_list([1, 5])

    assert Solution().getIntersectionNode(head_a, head_b) is None


def test_same_values_but_no_intersection():
    """值全相同但不是同一批节点 —— 必须按身份比较，不能按 val。"""
    Solution = _load("intersection", "相交链表.py").Solution

    head_a = make_list([1, 2, 3])
    head_b = make_list([1, 2, 3])

    assert Solution().getIntersectionNode(head_a, head_b) is None


def test_intersection_returns_first_node():
    """必须返回第一个交点，而不是共享段的最后一个节点。"""
    Solution = _load("intersection", "相交链表.py").Solution

    common = make_list([1, 2, 3])
    head_a = append_to(make_list([7]), common)
    head_b = append_to(make_list([9]), common)

    result = Solution().getIntersectionNode(head_a, head_b)
    assert result is common
    assert result.val == 1


# -------------------------------------------------------------- 4. 有效的括号

def test_valid_parentheses_basic():
    Solution = _load("valid_parentheses", "有效的括号.py").Solution
    assert Solution().isValid("()") is True
    assert Solution().isValid("()[]{}") is True


def test_valid_parentheses_nested():
    Solution = _load("valid_parentheses", "有效的括号.py").Solution
    assert Solution().isValid("{[]}") is True
    assert Solution().isValid("([{}])") is True


def test_valid_parentheses_wrong_type():
    """左右括号数量对，但类型不匹配。"""
    Solution = _load("valid_parentheses", "有效的括号.py").Solution
    assert Solution().isValid("(]") is False
    assert Solution().isValid("(}") is False


def test_valid_parentheses_wrong_order():
    """数量完全相等，但闭包顺序非法 —— 只数个数会误判。"""
    Solution = _load("valid_parentheses", "有效的括号.py").Solution
    assert Solution().isValid("([)]") is False
    assert Solution().isValid("){") is False


def test_valid_parentheses_unclosed():
    """只有左括号，扫描结束时栈不为空。"""
    Solution = _load("valid_parentheses", "有效的括号.py").Solution
    assert Solution().isValid("(") is False
    assert Solution().isValid("(((") is False
    assert Solution().isValid("(()") is False


def test_valid_parentheses_extra_closing():
    """栈空时遇到右括号，不能越界取栈顶。"""
    Solution = _load("valid_parentheses", "有效的括号.py").Solution
    assert Solution().isValid(")") is False
    assert Solution().isValid("]") is False
    assert Solution().isValid("())") is False


# ------------------------------------------------------ 5. 买卖股票的最佳时机

def test_max_profit_classic():
    Solution = _load("max_profit", "买卖股票的最佳时机.py").Solution
    assert Solution().maxProfit([7, 1, 5, 3, 6, 4]) == 5


def test_max_profit_all_declining():
    """一路下跌 —— 不能交易，必须返回 0 而不是负数。"""
    Solution = _load("max_profit", "买卖股票的最佳时机.py").Solution
    assert Solution().maxProfit([7, 6, 4, 3, 1]) == 0


def test_max_profit_single():
    Solution = _load("max_profit", "买卖股票的最佳时机.py").Solution
    assert Solution().maxProfit([1]) == 0
    assert Solution().maxProfit([5]) == 0


def test_max_profit_min_after_best_sell():
    """最低价出现在最优卖出日之后，不能被提前使用。"""
    Solution = _load("max_profit", "买卖股票的最佳时机.py").Solution
    assert Solution().maxProfit([2, 4, 1]) == 2


def test_max_profit_late_min():
    Solution = _load("max_profit", "买卖股票的最佳时机.py").Solution
    assert Solution().maxProfit([3, 2, 6, 5, 0, 3]) == 4
    assert Solution().maxProfit([1, 2]) == 1


# -------------------------------------------------- 6. 二叉树的中序遍历

def test_inorder_classic():
    Solution = _load("inorder_traversal", "二叉树的中序遍历.py").Solution
    assert Solution().inorderTraversal(make_tree([1, None, 2, 3])) == [1, 3, 2]


def test_inorder_empty():
    Solution = _load("inorder_traversal", "二叉树的中序遍历.py").Solution
    assert Solution().inorderTraversal(None) == []


def test_inorder_single():
    Solution = _load("inorder_traversal", "二叉树的中序遍历.py").Solution
    assert Solution().inorderTraversal(make_tree([1])) == [1]


def test_inorder_balanced():
    Solution = _load("inorder_traversal", "二叉树的中序遍历.py").Solution
    assert Solution().inorderTraversal(make_tree([2, 1, 3])) == [1, 2, 3]


def test_inorder_bst_sorted():
    """BST 的中序遍历必须严格递增。"""
    Solution = _load("inorder_traversal", "二叉树的中序遍历.py").Solution
    root = make_tree([3, 1, None, None, 2])
    assert Solution().inorderTraversal(root) == [1, 2, 3]


def test_inorder_with_negative():
    Solution = _load("inorder_traversal", "二叉树的中序遍历.py").Solution
    root = make_tree([-1, -2, -3])
    assert Solution().inorderTraversal(root) == [-2, -1, -3]


# ---------------------------------------------------- 7. 二叉树的最大深度

def test_max_depth_classic():
    Solution = _load("max_depth", "二叉树的最大深度.py").Solution
    root = make_tree([3, 9, 20, None, None, 15, 7])
    assert Solution().maxDepth(root) == 3


def test_max_depth_empty():
    Solution = _load("max_depth", "二叉树的最大深度.py").Solution
    assert Solution().maxDepth(None) == 0


def test_max_depth_single():
    """深度按节点数算：单节点树为 1，不是 0。"""
    Solution = _load("max_depth", "二叉树的最大深度.py").Solution
    assert Solution().maxDepth(make_tree([1])) == 1


def test_max_depth_left_child_only():
    Solution = _load("max_depth", "二叉树的最大深度.py").Solution
    assert Solution().maxDepth(make_tree([1, 2])) == 2


def test_max_depth_right_chain():
    """只有右孩子的退化链。"""
    Solution = _load("max_depth", "二叉树的最大深度.py").Solution
    root = make_tree([1, None, 2, None, 3])
    assert Solution().maxDepth(root) == 3


def test_max_depth_unbalanced():
    Solution = _load("max_depth", "二叉树的最大深度.py").Solution
    root = make_tree([1, 2, 3, 4, None, None, None, 5])
    assert Solution().maxDepth(root) == 4


# ---------------------------------------------------------------- 8. 合并区间

def test_merge_classic():
    Solution = _load("merge_intervals", "合并区间.py").Solution
    intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
    assert Solution().merge(intervals) == [[1, 6], [8, 10], [15, 18]]


def test_merge_touching():
    """端点相接也算重叠：[1,4] 与 [4,5] 合并为 [1,5]。"""
    Solution = _load("merge_intervals", "合并区间.py").Solution
    assert Solution().merge([[1, 4], [4, 5]]) == [[1, 5]]


def test_merge_contained():
    """完全包含：end 必须取 max，不能缩水成 [1,3]。"""
    Solution = _load("merge_intervals", "合并区间.py").Solution
    assert Solution().merge([[1, 4], [2, 3]]) == [[1, 4]]
    assert Solution().merge([[1, 10], [2, 3], [4, 5]]) == [[1, 10]]


def test_merge_unsorted():
    Solution = _load("merge_intervals", "合并区间.py").Solution
    assert Solution().merge([[1, 4], [0, 4]]) == [[0, 4]]
    assert Solution().merge([[2, 6], [1, 3]]) == [[1, 6]]


def test_merge_no_overlap():
    Solution = _load("merge_intervals", "合并区间.py").Solution
    assert Solution().merge([[1, 4], [5, 6]]) == [[1, 4], [5, 6]]
    assert Solution().merge([[1, 2]]) == [[1, 2]]


def test_merge_empty():
    Solution = _load("merge_intervals", "合并区间.py").Solution
    assert Solution().merge([]) == []


def test_merge_many_into_one():
    Solution = _load("merge_intervals", "合并区间.py").Solution
    intervals = [[1, 10], [2, 3], [4, 5], [6, 7]]
    assert Solution().merge(intervals) == [[1, 10]]


# ---------------------------------------------------------------- 9. 反转链表

def test_reverse_empty():
    Solution = _load("reverse_list", "反转链表.py").Solution
    assert Solution().reverseList(None) is None


def test_reverse_single():
    Solution = _load("reverse_list", "反转链表.py").Solution
    result = Solution().reverseList(make_list([1]))
    assert list_values(result) == [1]


def test_reverse_two():
    Solution = _load("reverse_list", "反转链表.py").Solution
    result = Solution().reverseList(make_list([1, 2]))
    assert list_values(result) == [2, 1]


def test_reverse_multiple():
    Solution = _load("reverse_list", "反转链表.py").Solution
    result = Solution().reverseList(make_list([1, 2, 3, 4, 5]))
    assert list_values(result) == [5, 4, 3, 2, 1]


def test_reverse_duplicates():
    """值重复也要按节点顺序反转，不能按值去重。"""
    Solution = _load("reverse_list", "反转链表.py").Solution
    result = Solution().reverseList(make_list([1, 1, 2, 1]))
    assert list_values(result) == [1, 2, 1, 1]


# -------------------------------------------------------------- 10. 回文链表

def test_palindrome_even():
    Solution = _load("palindrome_list", "回文链表.py").Solution
    assert Solution().isPalindrome(make_list([1, 2, 2, 1])) is True


def test_palindrome_odd():
    Solution = _load("palindrome_list", "回文链表.py").Solution
    assert Solution().isPalindrome(make_list([1, 2, 3, 2, 1])) is True


def test_palindrome_single():
    Solution = _load("palindrome_list", "回文链表.py").Solution
    assert Solution().isPalindrome(make_list([1])) is True


def test_palindrome_empty():
    """LeetCode 保证至少一个节点；空链表按回文处理，实现天然兼容。"""
    Solution = _load("palindrome_list", "回文链表.py").Solution
    assert Solution().isPalindrome(None) is True


def test_palindrome_two_nodes():
    Solution = _load("palindrome_list", "回文链表.py").Solution
    assert Solution().isPalindrome(make_list([1, 2])) is False
    assert Solution().isPalindrome(make_list([1, 1])) is True


def test_palindrome_broken_mirror():
    Solution = _load("palindrome_list", "回文链表.py").Solution
    assert Solution().isPalindrome(make_list([1, 1, 2, 1])) is False
    assert Solution().isPalindrome(make_list([1, 2, 1, 1])) is False


def test_palindrome_with_negative():
    Solution = _load("palindrome_list", "回文链表.py").Solution
    assert Solution().isPalindrome(make_list([-1, 0, -1])) is True


# -------------------------------------------------------------- 11. 字符串解码

def test_decode_basic():
    Solution = _load("decode_string", "字符串解码.py").Solution
    assert Solution().decodeString("3[a]2[bc]") == "aaabcbc"
    assert Solution().decodeString("3[a]") == "aaa"


def test_decode_nested():
    Solution = _load("decode_string", "字符串解码.py").Solution
    assert Solution().decodeString("3[a2[c]]") == "accaccacc"
    assert Solution().decodeString("2[3[a]]") == "aaaaaa"


def test_decode_mixed_with_plain_chars():
    Solution = _load("decode_string", "字符串解码.py").Solution
    assert Solution().decodeString("2[abc]3[cd]ef") == "abcabccdcdcdef"
    assert Solution().decodeString("abc3[cd]xyz") == "abccdcdcdxyz"


def test_decode_multi_digit():
    """重复次数可能是多位数，不能只取一位。"""
    Solution = _load("decode_string", "字符串解码.py").Solution
    assert Solution().decodeString("10[a]") == "a" * 10
    assert Solution().decodeString("2[10[b]]") == "b" * 20


def test_decode_plain_text():
    Solution = _load("decode_string", "字符串解码.py").Solution
    assert Solution().decodeString("") == ""
    assert Solution().decodeString("a") == "a"
    assert Solution().decodeString("abc") == "abc"


# -------------------------------------------------------------- 12. 反转二叉树

def test_invert_classic():
    Solution = _load("invert_tree", "反转二叉树.py").Solution
    result = Solution().invertTree(make_tree([4, 2, 7, 1, 3, 6, 9]))
    assert level_order(result) == [4, 7, 2, 9, 6, 3, 1]


def test_invert_empty():
    Solution = _load("invert_tree", "反转二叉树.py").Solution
    assert Solution().invertTree(None) is None


def test_invert_single():
    Solution = _load("invert_tree", "反转二叉树.py").Solution
    result = Solution().invertTree(make_tree([1]))
    assert level_order(result) == [1]


def test_invert_single_child():
    """只有一个孩子时，翻转会把孩子换到另一侧。"""
    Solution = _load("invert_tree", "反转二叉树.py").Solution
    left_only = Solution().invertTree(make_tree([1, 2]))
    assert level_order(left_only) == [1, None, 2]

    right_only = Solution().invertTree(make_tree([1, None, 2]))
    assert level_order(right_only) == [1, 2]


def test_invert_twice_restores():
    Solution = _load("invert_tree", "反转二叉树.py").Solution
    root = make_tree([4, 2, 7, 1, 3, 6, 9])
    solution = Solution()
    solution.invertTree(root)
    solution.invertTree(root)
    assert level_order(root) == [4, 2, 7, 1, 3, 6, 9]


# -------------------------------------------------------------- 13. 对称二叉树

def test_symmetric_classic():
    Solution = _load("symmetric_tree", "对称二叉树.py").Solution
    assert Solution().isSymmetric(make_tree([1, 2, 2, 3, 4, 4, 3])) is True


def test_symmetric_wrong_structure():
    """值相同但左右的结构不对应，必须交叉比较。"""
    Solution = _load("symmetric_tree", "对称二叉树.py").Solution
    assert Solution().isSymmetric(make_tree([1, 2, 2, None, 3, None, 3])) is False


def test_symmetric_empty_and_single():
    Solution = _load("symmetric_tree", "对称二叉树.py").Solution
    assert Solution().isSymmetric(None) is True
    assert Solution().isSymmetric(make_tree([1])) is True


def test_symmetric_simple():
    Solution = _load("symmetric_tree", "对称二叉树.py").Solution
    assert Solution().isSymmetric(make_tree([1, 2, 2])) is True
    assert Solution().isSymmetric(make_tree([1, 2, 3])) is False


def test_symmetric_inorder_palindrome_not_enough():
    """中序遍历是回文但结构不对称 —— 不能只比较中序序列。"""
    Solution = _load("symmetric_tree", "对称二叉树.py").Solution
    root = make_tree([1, 2, 2, 2, None, 2])
    assert Solution().isSymmetric(root) is False


# ---------------------------------------------------------------- 14. 轮转数组

def test_rotate_classic():
    Solution = _load("rotate_array", "轮转数组.py").Solution
    nums = [1, 2, 3, 4, 5, 6, 7]
    result = Solution().rotate(nums, 3)
    assert nums == [5, 6, 7, 1, 2, 3, 4]
    assert result is None


def test_rotate_with_negative():
    Solution = _load("rotate_array", "轮转数组.py").Solution
    nums = [-1, -100, 3, 99]
    Solution().rotate(nums, 2)
    assert nums == [3, 99, -1, -100]


def test_rotate_single():
    Solution = _load("rotate_array", "轮转数组.py").Solution
    nums = [1]
    Solution().rotate(nums, 0)
    assert nums == [1]

    nums = [1]
    Solution().rotate(nums, 5)
    assert nums == [1]


def test_rotate_k_greater_than_length():
    """k 大于 n 时等价于转 k % n 次。"""
    Solution = _load("rotate_array", "轮转数组.py").Solution
    nums = [1, 2]
    Solution().rotate(nums, 3)
    assert nums == [2, 1]

    nums = [1, 2, 3]
    Solution().rotate(nums, 5)
    assert nums == [2, 3, 1]


def test_rotate_k_multiple_of_length():
    """k 是 n 的整数倍，数组应保持不变。"""
    Solution = _load("rotate_array", "轮转数组.py").Solution
    nums = [1, 2, 3, 4]
    Solution().rotate(nums, 4)
    assert nums == [1, 2, 3, 4]

    nums = [1, 2, 3, 4]
    Solution().rotate(nums, 8)
    assert nums == [1, 2, 3, 4]


def test_rotate_zero():
    Solution = _load("rotate_array", "轮转数组.py").Solution
    nums = [1, 2, 3]
    Solution().rotate(nums, 0)
    assert nums == [1, 2, 3]


# --------------------------------------------------------- 15. 字母异位词分组

def test_group_anagrams_classic():
    Solution = _load("group_anagrams", "字母异位词分组.py").Solution
    groups = Solution().groupAnagrams(
        ["eat", "tea", "tan", "ate", "nat", "bat"]
    )
    assert normalize_groups(groups) == [
        ["ate", "eat", "tea"],
        ["bat"],
        ["nat", "tan"],
    ]


def test_group_anagrams_empty_input():
    Solution = _load("group_anagrams", "字母异位词分组.py").Solution
    assert Solution().groupAnagrams([]) == []


def test_group_anagrams_empty_string():
    Solution = _load("group_anagrams", "字母异位词分组.py").Solution
    assert Solution().groupAnagrams([""]) == [[""]]


def test_group_anagrams_single():
    Solution = _load("group_anagrams", "字母异位词分组.py").Solution
    assert Solution().groupAnagrams(["a"]) == [["a"]]


def test_group_anagrams_multiple_groups():
    Solution = _load("group_anagrams", "字母异位词分组.py").Solution
    groups = Solution().groupAnagrams(["abc", "bca", "cab", "xyz"])
    assert normalize_groups(groups) == [
        ["abc", "bca", "cab"],
        ["xyz"],
    ]


def test_group_anagrams_do_not_merge_different_counts():
    """字母种类不同，即使长度相同也不能合并。"""
    Solution = _load("group_anagrams", "字母异位词分组.py").Solution
    groups = Solution().groupAnagrams(["ddddddddddg", "dgggggggggg"])
    assert normalize_groups(groups) == [
        ["ddddddddddg"],
        ["dgggggggggg"],
    ]


# ---------------------------------------------------------------- 16. 环形链表

def test_cycle_empty():
    Solution = _load("linked_list_cycle", "环形链表.py").Solution
    assert Solution().hasCycle(None) is False


def test_cycle_single_no_cycle():
    Solution = _load("linked_list_cycle", "环形链表.py").Solution
    assert Solution().hasCycle(make_cycle([1], -1)) is False


def test_cycle_single_self_loop():
    Solution = _load("linked_list_cycle", "环形链表.py").Solution
    assert Solution().hasCycle(make_cycle([1], 0)) is True


def test_cycle_classic():
    Solution = _load("linked_list_cycle", "环形链表.py").Solution
    assert Solution().hasCycle(make_cycle([3, 2, 0, -4], 1)) is True


def test_cycle_no_cycle():
    Solution = _load("linked_list_cycle", "环形链表.py").Solution
    assert Solution().hasCycle(make_cycle([1, 2, 3], -1)) is False


def test_cycle_duplicate_values_without_cycle():
    """值重复但节点不重复，不能按 val 判环。"""
    Solution = _load("linked_list_cycle", "环形链表.py").Solution
    assert Solution().hasCycle(make_cycle([1, 1], -1)) is False


# ---------------------------------------------------------------- 17. 最小栈

def test_min_stack_classic():
    MinStack = _load("min_stack", "最小栈.py").MinStack
    stack = MinStack()
    stack.push(-2)
    stack.push(0)
    stack.push(-3)
    assert stack.getMin() == -3
    assert stack.pop() is None
    assert stack.top() == 0
    assert stack.getMin() == -2


def test_min_stack_single():
    MinStack = _load("min_stack", "最小栈.py").MinStack
    stack = MinStack()
    stack.push(5)
    assert stack.top() == 5
    assert stack.getMin() == 5
    assert stack.pop() is None


def test_min_stack_duplicates():
    """重复最小值：弹出一个后，getMin 仍应正确。"""
    MinStack = _load("min_stack", "最小栈.py").MinStack
    stack = MinStack()
    stack.push(0)
    stack.push(0)
    assert stack.getMin() == 0
    stack.pop()
    assert stack.top() == 0
    assert stack.getMin() == 0


def test_min_stack_negative():
    MinStack = _load("min_stack", "最小栈.py").MinStack
    stack = MinStack()
    stack.push(-1)
    stack.push(-2)
    stack.push(-3)
    assert stack.getMin() == -3
    stack.pop()
    assert stack.getMin() == -2
    stack.pop()
    assert stack.getMin() == -1


def test_min_stack_push_larger():
    """压入更大的值不改变当前最小值。"""
    MinStack = _load("min_stack", "最小栈.py").MinStack
    stack = MinStack()
    stack.push(2)
    stack.push(3)
    assert stack.top() == 3
    assert stack.getMin() == 2
    stack.pop()
    assert stack.top() == 2
    assert stack.getMin() == 2


# ---------------------------------------------------------- 18. 二叉树的直径

def test_diameter_single():
    Solution = _load("tree_diameter", "二叉树的直径.py").Solution
    assert Solution().diameterOfBinaryTree(make_tree([1])) == 0


def test_diameter_two_nodes():
    Solution = _load("tree_diameter", "二叉树的直径.py").Solution
    assert Solution().diameterOfBinaryTree(make_tree([1, 2])) == 1


def test_diameter_three_nodes():
    Solution = _load("tree_diameter", "二叉树的直径.py").Solution
    assert Solution().diameterOfBinaryTree(make_tree([1, 2, 3])) == 2


def test_diameter_classic():
    Solution = _load("tree_diameter", "二叉树的直径.py").Solution
    root = make_tree([1, 2, 3, 4, 5])
    assert Solution().diameterOfBinaryTree(root) == 3


def test_diameter_skewed():
    """退化成链：直径就是链上的边数。"""
    Solution = _load("tree_diameter", "二叉树的直径.py").Solution
    root = make_tree([1, 2, None, 3, None, 4])
    assert Solution().diameterOfBinaryTree(root) == 3


# -------------------------------------- 19. 将有序数组转换为二叉搜索树

def test_sorted_array_empty():
    Solution = _load("sorted_array_to_bst",
                     "将有序数组转换为二叉搜索树.py").Solution
    assert Solution().sortedArrayToBST([]) is None


def test_sorted_array_single():
    Solution = _load("sorted_array_to_bst",
                     "将有序数组转换为二叉搜索树.py").Solution
    root = Solution().sortedArrayToBST([1])
    assert inorder_values(root) == [1]
    assert tree_height(root) == 1


def test_sorted_array_classic():
    """结果不唯一：验证中序序列与平衡性，而不是固定形状。"""
    Solution = _load("sorted_array_to_bst",
                     "将有序数组转换为二叉搜索树.py").Solution
    nums = [-10, -3, 0, 5, 9]
    root = Solution().sortedArrayToBST(nums)
    assert inorder_values(root) == nums
    assert is_balanced(root) is True


def test_sorted_array_perfect():
    Solution = _load("sorted_array_to_bst",
                     "将有序数组转换为二叉搜索树.py").Solution
    nums = [1, 2, 3, 4, 5, 6, 7]
    root = Solution().sortedArrayToBST(nums)
    assert inorder_values(root) == nums
    assert is_balanced(root) is True
    assert tree_height(root) == 3


def test_sorted_array_even_length():
    Solution = _load("sorted_array_to_bst",
                     "将有序数组转换为二叉搜索树.py").Solution
    root = Solution().sortedArrayToBST([1, 2])
    assert inorder_values(root) == [1, 2]
    assert is_balanced(root) is True


# ---------------------------------------------- 20. 无重复字符的最长子串

def test_longest_substring_classic():
    Solution = _load("longest_substring",
                     "无重复字符的最长子串.py").Solution
    assert Solution().lengthOfLongestSubstring("abcabcbb") == 3


def test_longest_substring_all_same():
    Solution = _load("longest_substring",
                     "无重复字符的最长子串.py").Solution
    assert Solution().lengthOfLongestSubstring("bbbbb") == 1


def test_longest_substring_subsequence_trap():
    """最长的是子串 "wke"，不是子序列 "pwke"。"""
    Solution = _load("longest_substring",
                     "无重复字符的最长子串.py").Solution
    assert Solution().lengthOfLongestSubstring("pwwkew") == 3


def test_longest_substring_empty_and_space():
    Solution = _load("longest_substring",
                     "无重复字符的最长子串.py").Solution
    assert Solution().lengthOfLongestSubstring("") == 0
    assert Solution().lengthOfLongestSubstring(" ") == 1


def test_longest_substring_left_never_moves_back():
    """abba：最后一次出现的 a 已在窗口外，left 不能回退。"""
    Solution = _load("longest_substring",
                     "无重复字符的最长子串.py").Solution
    assert Solution().lengthOfLongestSubstring("abba") == 2


def test_longest_substring_stale_last_occurrence():
    Solution = _load("longest_substring",
                     "无重复字符的最长子串.py").Solution
    assert Solution().lengthOfLongestSubstring("tmmzuxt") == 5


# ------------------------------------------ 21. 除了自身以外数组的乘积

def test_product_except_self_classic():
    Solution = _load("product_except_self",
                     "除了自身以外数组的乘积.py").Solution
    assert Solution().productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]


def test_product_except_self_with_zero():
    Solution = _load("product_except_self",
                     "除了自身以外数组的乘积.py").Solution
    assert Solution().productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]


def test_product_except_self_multiple_zeros():
    Solution = _load("product_except_self",
                     "除了自身以外数组的乘积.py").Solution
    assert Solution().productExceptSelf([0, 0]) == [0, 0]


def test_product_except_self_two_elements():
    Solution = _load("product_except_self",
                     "除了自身以外数组的乘积.py").Solution
    assert Solution().productExceptSelf([2, 3]) == [3, 2]


def test_product_except_self_single_element():
    Solution = _load("product_except_self",
                     "除了自身以外数组的乘积.py").Solution
    assert Solution().productExceptSelf([5]) == [1]


def test_product_except_self_negative():
    Solution = _load("product_except_self",
                     "除了自身以外数组的乘积.py").Solution
    assert Solution().productExceptSelf([-2, -3, 4]) == [-12, -8, 6]


# ------------------------------------------------------------ 22. 环形链表 II

def test_cycle_entry_empty():
    Solution = _load("cycle_entry", "环形链表 II.py").Solution
    assert Solution().detectCycle(None) is None


def test_cycle_entry_single_no_cycle():
    Solution = _load("cycle_entry", "环形链表 II.py").Solution
    assert Solution().detectCycle(make_cycle([1], -1)) is None


def test_cycle_entry_single_self_loop():
    Solution = _load("cycle_entry", "环形链表 II.py").Solution
    head = make_cycle([1], 0)
    assert Solution().detectCycle(head) is head


def test_cycle_entry_classic():
    Solution = _load("cycle_entry", "环形链表 II.py").Solution
    head = make_cycle([3, 2, 0, -4], 1)
    expected = node_at(head, 1)
    assert Solution().detectCycle(head) is expected


def test_cycle_entry_at_head():
    Solution = _load("cycle_entry", "环形链表 II.py").Solution
    head = make_cycle([1, 2, 3], 0)
    assert Solution().detectCycle(head) is head


def test_cycle_entry_at_tail():
    Solution = _load("cycle_entry", "环形链表 II.py").Solution
    head = make_cycle([1, 2, 3, 4], 3)
    expected = node_at(head, 3)
    assert Solution().detectCycle(head) is expected


def test_cycle_entry_duplicate_values_without_cycle():
    """值重复但无环，不能按 val 判环。"""
    Solution = _load("cycle_entry", "环形链表 II.py").Solution
    assert Solution().detectCycle(make_cycle([1, 1, 2], -1)) is None


# ---------------------------------------------------------------- 23. 每日温度

def test_daily_temperatures_classic():
    Solution = _load("daily_temperatures", "每日温度.py").Solution
    temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
    assert Solution().dailyTemperatures(temperatures) == [1, 1, 4, 2, 1, 1, 0, 0]


def test_daily_temperatures_increasing():
    Solution = _load("daily_temperatures", "每日温度.py").Solution
    assert Solution().dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]


def test_daily_temperatures_decreasing():
    Solution = _load("daily_temperatures", "每日温度.py").Solution
    assert Solution().dailyTemperatures([90, 60, 30]) == [0, 0, 0]


def test_daily_temperatures_equal():
    """温度相等不算「更高」。"""
    Solution = _load("daily_temperatures", "每日温度.py").Solution
    assert Solution().dailyTemperatures([73, 73, 73]) == [0, 0, 0]


def test_daily_temperatures_single():
    Solution = _load("daily_temperatures", "每日温度.py").Solution
    assert Solution().dailyTemperatures([1]) == [0]


def test_daily_temperatures_multiple_pops():
    """一天的高温要连续解答多个历史日子。"""
    Solution = _load("daily_temperatures", "每日温度.py").Solution
    assert Solution().dailyTemperatures([70, 60, 50, 80]) == [3, 2, 1, 0]


# ------------------------------------------------------ 24. 二叉树的层序遍历

def test_level_order_classic():
    Solution = _load("level_order", "二叉树的层序遍历.py").Solution
    root = make_tree([3, 9, 20, None, None, 15, 7])
    assert Solution().levelOrder(root) == [[3], [9, 20], [15, 7]]


def test_level_order_empty():
    Solution = _load("level_order", "二叉树的层序遍历.py").Solution
    assert Solution().levelOrder(None) == []


def test_level_order_single():
    Solution = _load("level_order", "二叉树的层序遍历.py").Solution
    assert Solution().levelOrder(make_tree([1])) == [[1]]


def test_level_order_asymmetric():
    Solution = _load("level_order", "二叉树的层序遍历.py").Solution
    root = make_tree([1, 2, 3, 4, None, None, 5])
    assert Solution().levelOrder(root) == [[1], [2, 3], [4, 5]]


def test_level_order_left_chain():
    Solution = _load("level_order", "二叉树的层序遍历.py").Solution
    root = make_tree([1, 2, None, 3])
    assert Solution().levelOrder(root) == [[1], [2], [3]]


def test_level_order_right_chain():
    Solution = _load("level_order", "二叉树的层序遍历.py").Solution
    root = make_tree([1, None, 2, None, 3])
    assert Solution().levelOrder(root) == [[1], [2], [3]]


# ------------------------------------------------------ 25. 缺失的第一个正数

def test_first_missing_positive_classic():
    Solution = _load("first_missing_positive",
                     "缺失的第一个正数.py").Solution
    assert Solution().firstMissingPositive([1, 2, 0]) == 3


def test_first_missing_positive_with_negative():
    Solution = _load("first_missing_positive",
                     "缺失的第一个正数.py").Solution
    assert Solution().firstMissingPositive([3, 4, -1, 1]) == 2


def test_first_missing_positive_all_large():
    Solution = _load("first_missing_positive",
                     "缺失的第一个正数.py").Solution
    assert Solution().firstMissingPositive([7, 8, 9, 11, 12]) == 1


def test_first_missing_positive_single():
    Solution = _load("first_missing_positive",
                     "缺失的第一个正数.py").Solution
    assert Solution().firstMissingPositive([1]) == 2
    assert Solution().firstMissingPositive([2]) == 1


def test_first_missing_positive_duplicates():
    """重复值不能让 res 卡住或重复计算。"""
    Solution = _load("first_missing_positive",
                     "缺失的第一个正数.py").Solution
    assert Solution().firstMissingPositive([1, 1]) == 2


def test_first_missing_positive_full_prefix():
    """1..n 全部出现，答案是 n + 1。"""
    Solution = _load("first_missing_positive",
                     "缺失的第一个正数.py").Solution
    assert Solution().firstMissingPositive([1, 2, 3]) == 4
    assert Solution().firstMissingPositive([1, 2, 3, 4]) == 5


def test_first_missing_positive_all_non_positive():
    Solution = _load("first_missing_positive",
                     "缺失的第一个正数.py").Solution
    assert Solution().firstMissingPositive([-1, -2]) == 1


def test_first_missing_positive_unsorted():
    Solution = _load("first_missing_positive",
                     "缺失的第一个正数.py").Solution
    assert Solution().firstMissingPositive([2, 1]) == 3


def test_first_missing_positive_empty():
    """题目约束 n >= 1；空数组按缺失 1 处理。"""
    Solution = _load("first_missing_positive",
                     "缺失的第一个正数.py").Solution
    assert Solution().firstMissingPositive([]) == 1


# ---------------------------------------------------------------- 26. 两数相加

def test_add_two_numbers_classic():
    Solution = _load("add_two_numbers", "两数相加.py").Solution
    result = Solution().addTwoNumbers(make_list([2, 4, 3]),
                                      make_list([5, 6, 4]))
    assert list_values(result) == [7, 0, 8]


def test_add_two_numbers_zeros():
    Solution = _load("add_two_numbers", "两数相加.py").Solution
    result = Solution().addTwoNumbers(make_list([0]), make_list([0]))
    assert list_values(result) == [0]


def test_add_two_numbers_different_lengths():
    Solution = _load("add_two_numbers", "两数相加.py").Solution
    result = Solution().addTwoNumbers(make_list([9, 9, 9, 9]),
                                      make_list([9, 9, 9]))
    assert list_values(result) == [8, 9, 9, 0, 1]


def test_add_two_numbers_final_carry():
    Solution = _load("add_two_numbers", "两数相加.py").Solution
    result = Solution().addTwoNumbers(make_list([5]), make_list([5]))
    assert list_values(result) == [0, 1]


def test_add_two_numbers_carry_through():
    Solution = _load("add_two_numbers", "两数相加.py").Solution
    result = Solution().addTwoNumbers(make_list([1]), make_list([9, 9]))
    assert list_values(result) == [0, 0, 1]

    result = Solution().addTwoNumbers(make_list([9, 9]), make_list([1]))
    assert list_values(result) == [0, 0, 1]


# -------------------------------------------------- 27. 合并两个有序链表

def test_merge_lists_classic():
    Solution = _load("merge_lists", "合并两个有序链表.py").Solution
    result = Solution().mergeTwoLists(make_list([1, 2, 4]),
                                      make_list([1, 3, 4]))
    assert list_values(result) == [1, 1, 2, 3, 4, 4]


def test_merge_lists_both_empty():
    Solution = _load("merge_lists", "合并两个有序链表.py").Solution
    assert Solution().mergeTwoLists(None, None) is None


def test_merge_lists_one_empty():
    Solution = _load("merge_lists", "合并两个有序链表.py").Solution
    result = Solution().mergeTwoLists(None, make_list([0]))
    assert list_values(result) == [0]

    result = Solution().mergeTwoLists(make_list([5]), None)
    assert list_values(result) == [5]


def test_merge_lists_negative():
    Solution = _load("merge_lists", "合并两个有序链表.py").Solution
    result = Solution().mergeTwoLists(make_list([-10, -5, 0]),
                                      make_list([-3, 2, 9]))
    assert list_values(result) == [-10, -5, -3, 0, 2, 9]


def test_merge_lists_duplicates():
    Solution = _load("merge_lists", "合并两个有序链表.py").Solution
    result = Solution().mergeTwoLists(make_list([1, 1]),
                                      make_list([1, 1]))
    assert list_values(result) == [1, 1, 1, 1]


# ------------------------------------------------------------ 28. 二进制位得分

def test_binary_digit_score_equal():
    Solution = _load("binary_digit_score", "二进制位得分.py").Solution
    assert Solution().calculateScore(10, 12) == 4


def test_binary_digit_score_more_bits_in_a():
    Solution = _load("binary_digit_score", "二进制位得分.py").Solution
    assert Solution().calculateScore(14, 6) == 6
    assert Solution().calculateScore(3, 1) == 2


def test_binary_digit_score_fewer_bits_in_a():
    Solution = _load("binary_digit_score", "二进制位得分.py").Solution
    assert Solution().calculateScore(5, 15) == 2
    assert Solution().calculateScore(2, 3) == 2


def test_binary_digit_score_minimum():
    Solution = _load("binary_digit_score", "二进制位得分.py").Solution
    assert Solution().calculateScore(1, 1) == 1
    assert Solution().calculateScore(1, 2) == 1


def test_binary_digit_score_large_values():
    Solution = _load("binary_digit_score", "二进制位得分.py").Solution
    # 100 = 1100100 (3 个 1), 63 = 111111 (6 个 1) -> 6 // 3 = 2
    assert Solution().calculateScore(100, 63) == 2


# ------------------------------------------------ 29. 柱状图中最大的矩形

def test_largest_rectangle_classic():
    Solution = _load("largest_rectangle", "柱状图中最大的矩形.py").Solution
    assert Solution().largestRectangleArea([2, 1, 5, 6, 2, 3]) == 10


def test_largest_rectangle_two_bars():
    Solution = _load("largest_rectangle", "柱状图中最大的矩形.py").Solution
    assert Solution().largestRectangleArea([2, 4]) == 4


def test_largest_rectangle_single():
    Solution = _load("largest_rectangle", "柱状图中最大的矩形.py").Solution
    assert Solution().largestRectangleArea([1]) == 1


def test_largest_rectangle_all_zero():
    """全 0 时最大面积为 0 —— 抓 maxH 初始化成 -1 的 bug。"""
    Solution = _load("largest_rectangle", "柱状图中最大的矩形.py").Solution
    assert Solution().largestRectangleArea([0]) == 0


def test_largest_rectangle_equal_heights():
    Solution = _load("largest_rectangle", "柱状图中最大的矩形.py").Solution
    assert Solution().largestRectangleArea([2, 2]) == 4
    assert Solution().largestRectangleArea([1, 1]) == 2


def test_largest_rectangle_with_zero():
    Solution = _load("largest_rectangle", "柱状图中最大的矩形.py").Solution
    assert Solution().largestRectangleArea([4, 2, 0, 3, 2, 5]) == 6


# ------------------------------------------------------ 30. 验证二叉搜索树

def test_validate_bst_simple():
    Solution = _load("validate_bst", "验证二叉搜索树.py").Solution
    assert Solution().isValidBST(make_tree([2, 1, 3])) is True


def test_validate_bst_classic_invalid():
    Solution = _load("validate_bst", "验证二叉搜索树.py").Solution
    root = make_tree([5, 1, 4, None, None, 3, 6])
    assert Solution().isValidBST(root) is False


def test_validate_bst_grandchild_violation():
    """局部比较没问题，但祖先约束被违反。"""
    Solution = _load("validate_bst", "验证二叉搜索树.py").Solution
    root = make_tree([5, 4, 6, None, None, 3, 7])
    assert Solution().isValidBST(root) is False

    root = make_tree([10, 5, 15, None, None, 6, 20])
    assert Solution().isValidBST(root) is False


def test_validate_bst_duplicates():
    Solution = _load("validate_bst", "验证二叉搜索树.py").Solution
    assert Solution().isValidBST(make_tree([2, 2, 2])) is False


def test_validate_bst_empty_and_single():
    Solution = _load("validate_bst", "验证二叉搜索树.py").Solution
    assert Solution().isValidBST(None) is True
    assert Solution().isValidBST(make_tree([1])) is True


def test_validate_bst_int_limits():
    """边界值不能因为用 INT_MIN/INT_MAX 当哨兵而误判。"""
    Solution = _load("validate_bst", "验证二叉搜索树.py").Solution
    assert Solution().isValidBST(make_tree([2147483647])) is True
    assert Solution().isValidBST(make_tree([-2147483648])) is True


def test_validate_bst_larger_valid():
    Solution = _load("validate_bst", "验证二叉搜索树.py").Solution
    root = make_tree([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13])
    assert Solution().isValidBST(root) is True


# ---------------------------------------------------- 31. 合并整数后的最小值

def test_min_merged_integer_classic():
    Solution = _load("min_merged_integer",
                     "合并整数后的最小值.py").Solution
    # 固定配对 (70,41)->7041, (91,11)->9111
    assert Solution().minMergedInteger([70, 41, 91, 11]) == 7041


def test_min_merged_integer_multi_digit():
    Solution = _load("min_merged_integer",
                     "合并整数后的最小值.py").Solution
    assert Solution().minMergedInteger([10, 2, 30, 4]) == 102
    assert Solution().minMergedInteger([1, 23, 4, 56]) == 123


def test_min_merged_integer_min_from_later_pair():
    Solution = _load("min_merged_integer",
                     "合并整数后的最小值.py").Solution
    assert Solution().minMergedInteger([100, 1, 2, 3]) == 23


def test_min_merged_integer_small_values():
    Solution = _load("min_merged_integer",
                     "合并整数后的最小值.py").Solution
    assert Solution().minMergedInteger([9, 9]) == 99
    assert Solution().minMergedInteger([0, 0]) == 0
    assert Solution().minMergedInteger([12, 34]) == 1234


def test_min_merged_integer_leading_zero_merge():
    Solution = _load("min_merged_integer",
                     "合并整数后的最小值.py").Solution
    assert Solution().minMergedInteger([1, 0, 9, 9]) == 10


# ------------------------------------------ 32. 找到字符串中所有字母异位词

def test_find_anagrams_classic():
    Solution = _load("find_anagrams",
                     "找到字符串中所有字母异位词.py").Solution
    assert Solution().findAnagrams("cbaebabacd", "abc") == [0, 6]


def test_find_anagrams_overlapping():
    Solution = _load("find_anagrams",
                     "找到字符串中所有字母异位词.py").Solution
    assert Solution().findAnagrams("abab", "ab") == [0, 1, 2]


def test_find_anagrams_single_char():
    Solution = _load("find_anagrams",
                     "找到字符串中所有字母异位词.py").Solution
    assert Solution().findAnagrams("a", "a") == [0]


def test_find_anagrams_no_match():
    Solution = _load("find_anagrams",
                     "找到字符串中所有字母异位词.py").Solution
    assert Solution().findAnagrams("aa", "bb") == []


def test_find_anagrams_pattern_longer():
    Solution = _load("find_anagrams",
                     "找到字符串中所有字母异位词.py").Solution
    assert Solution().findAnagrams("abc", "abcd") == []


def test_find_anagrams_repeated_chars():
    Solution = _load("find_anagrams",
                     "找到字符串中所有字母异位词.py").Solution
    assert Solution().findAnagrams("aaaa", "aa") == [0, 1, 2]


def test_find_anagrams_empty_source():
    Solution = _load("find_anagrams",
                     "找到字符串中所有字母异位词.py").Solution
    assert Solution().findAnagrams("", "a") == []


# ------------------------------------------------------------ 33. 最长连续序列

def test_longest_consecutive_classic():
    Solution = _load("longest_consecutive", "最长连续序列.py").Solution
    assert Solution().longestConsecutive([100, 4, 200, 1, 3, 2]) == 4


def test_longest_consecutive_with_duplicates():
    Solution = _load("longest_consecutive", "最长连续序列.py").Solution
    nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    assert Solution().longestConsecutive(nums) == 9


def test_longest_consecutive_empty():
    Solution = _load("longest_consecutive", "最长连续序列.py").Solution
    assert Solution().longestConsecutive([]) == 0


def test_longest_consecutive_repeated():
    Solution = _load("longest_consecutive", "最长连续序列.py").Solution
    assert Solution().longestConsecutive([1, 2, 0, 1]) == 3
    assert Solution().longestConsecutive([1, 1, 1]) == 1


def test_longest_consecutive_negative():
    Solution = _load("longest_consecutive", "最长连续序列.py").Solution
    assert Solution().longestConsecutive([-1, 0, 1]) == 3


def test_longest_consecutive_single():
    Solution = _load("longest_consecutive", "最长连续序列.py").Solution
    assert Solution().longestConsecutive([5]) == 1


def test_longest_consecutive_multiple_runs():
    Solution = _load("longest_consecutive", "最长连续序列.py").Solution
    nums = [10, 5, 12, 3, 55, 30, 4, 11, 2, 1, 6]
    assert Solution().longestConsecutive(nums) == 6


# ------------------------------------------ 34. 删除链表的倒数第 N 个结点

def test_remove_nth_from_end_classic():
    Solution = _load("remove_nth_from_end",
                     "删除链表的倒数第 N 个结点.py").Solution
    result = Solution().removeNthFromEnd(make_list([1, 2, 3, 4, 5]), 2)
    assert list_values(result) == [1, 2, 3, 5]


def test_remove_nth_from_end_single():
    Solution = _load("remove_nth_from_end",
                     "删除链表的倒数第 N 个结点.py").Solution
    assert Solution().removeNthFromEnd(make_list([1]), 1) is None


def test_remove_nth_from_end_tail():
    Solution = _load("remove_nth_from_end",
                     "删除链表的倒数第 N 个结点.py").Solution
    result = Solution().removeNthFromEnd(make_list([1, 2]), 1)
    assert list_values(result) == [1]

    result = Solution().removeNthFromEnd(make_list([1, 2, 3]), 1)
    assert list_values(result) == [1, 2]


def test_remove_nth_from_end_head():
    Solution = _load("remove_nth_from_end",
                     "删除链表的倒数第 N 个结点.py").Solution
    result = Solution().removeNthFromEnd(make_list([1, 2]), 2)
    assert list_values(result) == [2]

    result = Solution().removeNthFromEnd(make_list([1, 2, 3]), 3)
    assert list_values(result) == [2, 3]


def test_remove_nth_from_end_middle():
    Solution = _load("remove_nth_from_end",
                     "删除链表的倒数第 N 个结点.py").Solution
    result = Solution().removeNthFromEnd(make_list([1, 2, 3, 4]), 3)
    assert list_values(result) == [1, 3, 4]


# ------------------------------------------ 35. 二叉搜索树中第 K 小的元素

def test_kth_smallest_basic():
    Solution = _load("kth_smallest", "二叉搜索树中第K小的元素.py").Solution
    assert Solution().kthSmallest(make_tree([3, 1, 4, None, 2]), 1) == 1
    assert Solution().kthSmallest(make_tree([3, 1, 4, None, 2]), 2) == 2
    assert Solution().kthSmallest(make_tree([3, 1, 4, None, 2]), 3) == 3


def test_kth_smallest_classic():
    Solution = _load("kth_smallest", "二叉搜索树中第K小的元素.py").Solution
    root = make_tree([5, 3, 6, 2, 4, None, None, 1])
    assert Solution().kthSmallest(root, 1) == 1
    assert Solution().kthSmallest(make_tree([5, 3, 6, 2, 4, None, None, 1]), 3) == 3


def test_kth_smallest_single():
    Solution = _load("kth_smallest", "二叉搜索树中第K小的元素.py").Solution
    assert Solution().kthSmallest(make_tree([1]), 1) == 1


def test_kth_smallest_max():
    """k = n 时取到最大值。"""
    Solution = _load("kth_smallest", "二叉搜索树中第K小的元素.py").Solution
    root = make_tree([5, 3, 6, 2, 4, None, None, 1])
    assert Solution().kthSmallest(root, 6) == 6


def test_kth_smallest_left_skewed():
    Solution = _load("kth_smallest", "二叉搜索树中第K小的元素.py").Solution
    values = [5, 4, None, 3, None, 2, None, 1]
    assert Solution().kthSmallest(make_tree(values), 1) == 1
    assert Solution().kthSmallest(make_tree(values), 5) == 5


def test_kth_smallest_right_skewed():
    Solution = _load("kth_smallest", "二叉搜索树中第K小的元素.py").Solution
    values = [1, None, 2, None, 3, None, 4]
    assert Solution().kthSmallest(make_tree(values), 2) == 2
    assert Solution().kthSmallest(make_tree(values), 4) == 4


# ------------------------------------------------ 36. 二叉树的右视图

def test_right_side_view_classic():
    Solution = _load("right_side_view", "二叉树的右视图.py").Solution
    root = make_tree([1, 2, 3, None, 5, None, 4])
    assert Solution().rightSideView(root) == [1, 3, 4]


def test_right_side_view_empty():
    Solution = _load("right_side_view", "二叉树的右视图.py").Solution
    assert Solution().rightSideView(None) == []


def test_right_side_view_single():
    Solution = _load("right_side_view", "二叉树的右视图.py").Solution
    assert Solution().rightSideView(make_tree([1])) == [1]


def test_right_side_view_left_leaning():
    """只有左孩子时，左孩子也能被看到。"""
    Solution = _load("right_side_view", "二叉树的右视图.py").Solution
    assert Solution().rightSideView(make_tree([1, 2])) == [1, 2]


def test_right_side_view_right_leaning():
    Solution = _load("right_side_view", "二叉树的右视图.py").Solution
    assert Solution().rightSideView(make_tree([1, None, 3])) == [1, 3]


def test_right_side_view_deep_left():
    """第 3 层只有左子树的节点，右优先 DFS 也要能补上。"""
    Solution = _load("right_side_view", "二叉树的右视图.py").Solution
    assert Solution().rightSideView(make_tree([1, 2, 3, 4])) == [1, 3, 4]


def test_right_side_view_missing_right():
    """右孩子缺失时，由左子树的右孩子补位。"""
    Solution = _load("right_side_view", "二叉树的右视图.py").Solution
    assert Solution().rightSideView(make_tree([1, 2, 3, None, 5])) == [1, 3, 5]


def test_right_side_view_asymmetric():
    Solution = _load("right_side_view", "二叉树的右视图.py").Solution
    root = make_tree([1, 2, 3, 4, None, None, 5])
    assert Solution().rightSideView(root) == [1, 3, 5]


# ------------------------------------------------------------ 37. 爬楼梯

def test_climb_stairs_small():
    Solution = _load("climb_stairs", "爬楼梯.py").Solution
    assert Solution().climbStairs(1) == 1
    assert Solution().climbStairs(2) == 2
    assert Solution().climbStairs(3) == 3


def test_climb_stairs_fibonacci():
    """前几项应是 1, 2, 3, 5, 8。"""
    Solution = _load("climb_stairs", "爬楼梯.py").Solution
    assert [Solution().climbStairs(n) for n in range(1, 6)] == [1, 2, 3, 5, 8]


def test_climb_stairs_larger():
    Solution = _load("climb_stairs", "爬楼梯.py").Solution
    assert Solution().climbStairs(10) == 89


def test_climb_stairs_max_constraint():
    Solution = _load("climb_stairs", "爬楼梯.py").Solution
    assert Solution().climbStairs(45) == 1836311903


# ---------------------------------------------------------------- 38. 移动零

def test_move_zeroes_classic():
    Solution = _load("move_zeroes", "移动零.py").Solution
    nums = [0, 1, 0, 3, 12]
    result = Solution().moveZeroes(nums)
    assert nums == [1, 3, 12, 0, 0]
    assert result is None


def test_move_zeroes_single():
    Solution = _load("move_zeroes", "移动零.py").Solution
    nums = [0]
    Solution().moveZeroes(nums)
    assert nums == [0]

    nums = [1]
    Solution().moveZeroes(nums)
    assert nums == [1]


def test_move_zeroes_all_zero():
    Solution = _load("move_zeroes", "移动零.py").Solution
    nums = [0, 0, 0]
    Solution().moveZeroes(nums)
    assert nums == [0, 0, 0]


def test_move_zeroes_no_zero():
    Solution = _load("move_zeroes", "移动零.py").Solution
    nums = [1, 2, 3]
    Solution().moveZeroes(nums)
    assert nums == [1, 2, 3]


def test_move_zeroes_zero_at_tail():
    Solution = _load("move_zeroes", "移动零.py").Solution
    nums = [1, 0]
    Solution().moveZeroes(nums)
    assert nums == [1, 0]


def test_move_zeroes_zero_at_head():
    Solution = _load("move_zeroes", "移动零.py").Solution
    nums = [0, 1]
    Solution().moveZeroes(nums)
    assert nums == [1, 0]


def test_move_zeroes_preserve_order():
    Solution = _load("move_zeroes", "移动零.py").Solution
    nums = [0, 1, 0, 0, 2]
    Solution().moveZeroes(nums)
    assert nums == [1, 2, 0, 0, 0]


# ------------------------------------------------------ 39. 和为 K 的子数组

def test_subarray_sum_classic():
    Solution = _load("subarray_sum", "和为 K 的子数组.py").Solution
    assert Solution().subarraySum([1, 1, 1], 2) == 2


def test_subarray_sum_basic():
    Solution = _load("subarray_sum", "和为 K 的子数组.py").Solution
    assert Solution().subarraySum([1, 2, 3], 3) == 2


def test_subarray_sum_with_negative_and_zero():
    Solution = _load("subarray_sum", "和为 K 的子数组.py").Solution
    assert Solution().subarraySum([1, -1, 0], 0) == 3


def test_subarray_sum_all_zeros():
    """前缀和全部相同，必须按出现次数统计。"""
    Solution = _load("subarray_sum", "和为 K 的子数组.py").Solution
    assert Solution().subarraySum([0, 0, 0], 0) == 6


def test_subarray_sum_negative_cancel():
    Solution = _load("subarray_sum", "和为 K 的子数组.py").Solution
    assert Solution().subarraySum([-1, -1, 1], 0) == 1


def test_subarray_sum_leetcode_example():
    Solution = _load("subarray_sum", "和为 K 的子数组.py").Solution
    nums = [3, 4, 7, 2, -3, 1, 4, 2]
    assert Solution().subarraySum(nums, 7) == 4


def test_subarray_sum_single():
    Solution = _load("subarray_sum", "和为 K 的子数组.py").Solution
    assert Solution().subarraySum([1], 0) == 0
    assert Solution().subarraySum([1], 1) == 1


def test_subarray_sum_empty():
    """LeetCode 保证 n >= 1；空数组返回 0。"""
    Solution = _load("subarray_sum", "和为 K 的子数组.py").Solution
    assert Solution().subarraySum([], 0) == 0


# ------------------------------------------ 40. 两两交换链表中的节点

def test_swap_pairs_classic():
    Solution = _load("swap_pairs", "两两交换链表中的节点.py").Solution
    result = Solution().swapPairs(make_list([1, 2, 3, 4]))
    assert list_values(result) == [2, 1, 4, 3]


def test_swap_pairs_odd_length():
    Solution = _load("swap_pairs", "两两交换链表中的节点.py").Solution
    result = Solution().swapPairs(make_list([1, 2, 3]))
    assert list_values(result) == [2, 1, 3]


def test_swap_pairs_single():
    Solution = _load("swap_pairs", "两两交换链表中的节点.py").Solution
    assert list_values(Solution().swapPairs(make_list([1]))) == [1]


def test_swap_pairs_empty():
    Solution = _load("swap_pairs", "两两交换链表中的节点.py").Solution
    assert Solution().swapPairs(None) is None


def test_swap_pairs_two():
    Solution = _load("swap_pairs", "两两交换链表中的节点.py").Solution
    result = Solution().swapPairs(make_list([1, 2]))
    assert list_values(result) == [2, 1]


def test_swap_pairs_long():
    Solution = _load("swap_pairs", "两两交换链表中的节点.py").Solution
    result = Solution().swapPairs(make_list([1, 2, 3, 4, 5, 6]))
    assert list_values(result) == [2, 1, 4, 3, 6, 5]


# ------------------------------------------------ 41. 随机链表的复制

def test_copy_random_list_classic():
    Solution = _load("copy_random_list", "随机链表的复制.py").Solution
    head = make_random_list([7, 13, 11, 10, 1], [None, 0, 4, 2, 0])
    copied = Solution().copyRandomList(head)
    assert random_list_signature(copied) == ([7, 13, 11, 10, 1],
                                             [None, 0, 4, 2, 0])


def test_copy_random_list_empty():
    Solution = _load("copy_random_list", "随机链表的复制.py").Solution
    assert Solution().copyRandomList(None) is None


def test_copy_random_list_single_random_none():
    Solution = _load("copy_random_list", "随机链表的复制.py").Solution
    copied = Solution().copyRandomList(make_random_list([7], [None]))
    assert random_list_signature(copied) == ([7], [None])


def test_copy_random_list_single_random_self():
    Solution = _load("copy_random_list", "随机链表的复制.py").Solution
    copied = Solution().copyRandomList(make_random_list([7], [0]))
    assert random_list_signature(copied) == ([7], [0])


def test_copy_random_list_all_none_random():
    Solution = _load("copy_random_list", "随机链表的复制.py").Solution
    head = make_random_list([1, 2, 3], [None, None, None])
    copied = Solution().copyRandomList(head)
    assert random_list_signature(copied) == ([1, 2, 3], [None, None, None])


def test_copy_random_list_duplicate_values():
    """值全部相同，必须按节点身份映射而不是按值映射。"""
    Solution = _load("copy_random_list", "随机链表的复制.py").Solution
    head = make_random_list([1, 1, 1], [2, 0, 1])
    copied = Solution().copyRandomList(head)
    assert random_list_signature(copied) == ([1, 1, 1], [2, 0, 1])


def test_copy_random_list_is_deep_copy():
    """新链表不能复用原链表的任何节点，且原链表保持不变。"""
    Solution = _load("copy_random_list", "随机链表的复制.py").Solution
    head = make_random_list([7, 13, 11, 10, 1], [None, 0, 4, 2, 0])
    original_before = random_list_signature(head)
    copied = Solution().copyRandomList(head)

    original_ids, copied_ids = set(), set()
    cur = head
    while cur is not None:
        original_ids.add(id(cur))
        cur = cur.next
    cur = copied
    while cur is not None:
        copied_ids.add(id(cur))
        cur = cur.next

    assert original_ids.isdisjoint(copied_ids)
    assert random_list_signature(head) == original_before


# ---------------------------------------------------------------- 42. 杨辉三角

def test_pascal_triangle_one_row():
    Solution = _load("pascal_triangle", "杨辉三角.py").Solution
    assert Solution().generate(1) == [[1]]


def test_pascal_triangle_two_rows():
    Solution = _load("pascal_triangle", "杨辉三角.py").Solution
    assert Solution().generate(2) == [[1], [1, 1]]


def test_pascal_triangle_classic():
    Solution = _load("pascal_triangle", "杨辉三角.py").Solution
    assert Solution().generate(5) == [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
        [1, 4, 6, 4, 1],
    ]


def test_pascal_triangle_row_lengths():
    Solution = _load("pascal_triangle", "杨辉三角.py").Solution
    triangle = Solution().generate(10)
    assert [len(row) for row in triangle] == list(range(1, 11))


def test_pascal_triangle_endpoints_and_symmetry():
    Solution = _load("pascal_triangle", "杨辉三角.py").Solution
    triangle = Solution().generate(8)
    for row in triangle:
        assert row[0] == 1
        assert row[-1] == 1
        assert row == row[::-1]


def test_pascal_triangle_recurrence():
    """中间项等于上一行相邻两项之和；第 i 行的行和应为 2 的 i 次方。"""
    Solution = _load("pascal_triangle", "杨辉三角.py").Solution
    triangle = Solution().generate(12)
    for i in range(1, len(triangle)):
        prev, cur = triangle[i - 1], triangle[i]
        for j in range(1, len(cur) - 1):
            assert cur[j] == prev[j - 1] + prev[j]
    assert [sum(row) for row in triangle] == [2 ** i for i in range(12)]


# ------------------------------------------------------ 43. 只出现一次的数字

def test_single_number_classic():
    Solution = _load("single_number", "只出现一次的数字.py").Solution
    assert Solution().singleNumber([2, 2, 1]) == 1


def test_single_number_single_element():
    Solution = _load("single_number", "只出现一次的数字.py").Solution
    assert Solution().singleNumber([1]) == 1


def test_single_number_zero():
    Solution = _load("single_number", "只出现一次的数字.py").Solution
    assert Solution().singleNumber([0, 1, 0]) == 1


def test_single_number_negative():
    Solution = _load("single_number", "只出现一次的数字.py").Solution
    assert Solution().singleNumber([-1, -1, -2]) == -2


def test_single_number_interleaved_pairs():
    Solution = _load("single_number", "只出现一次的数字.py").Solution
    assert Solution().singleNumber([7, 3, 3, 7, 9]) == 9
    assert Solution().singleNumber([10000, -10000, 10000]) == -10000


def test_single_number_answer_in_middle():
    Solution = _load("single_number", "只出现一次的数字.py").Solution
    assert Solution().singleNumber([4, 1, 2, 1, 2]) == 4


# ------------------------------------------------------ 44. 二叉树展开为链表

def test_flatten_classic():
    Solution = _load("flatten_binary_tree", "二叉树展开为链表.py").Solution
    root = make_tree([1, 2, 5, 3, 4, None, 6])
    assert Solution().flatten(root) is None
    assert flattened_values(root) == [1, 2, 3, 4, 5, 6]


def test_flatten_empty():
    Solution = _load("flatten_binary_tree", "二叉树展开为链表.py").Solution
    assert Solution().flatten(None) is None


def test_flatten_single():
    Solution = _load("flatten_binary_tree", "二叉树展开为链表.py").Solution
    root = make_tree([0])
    Solution().flatten(root)
    assert flattened_values(root) == [0]


def test_flatten_left_skewed():
    Solution = _load("flatten_binary_tree", "二叉树展开为链表.py").Solution
    root = make_tree([1, 2, None, 3])
    Solution().flatten(root)
    assert flattened_values(root) == [1, 2, 3]


def test_flatten_right_skewed():
    Solution = _load("flatten_binary_tree", "二叉树展开为链表.py").Solution
    root = make_tree([1, None, 2, None, 3])
    Solution().flatten(root)
    assert flattened_values(root) == [1, 2, 3]


def test_flatten_balanced():
    Solution = _load("flatten_binary_tree", "二叉树展开为链表.py").Solution
    root = make_tree([1, 2, 3, 4, 5, 6, 7])
    Solution().flatten(root)
    assert flattened_values(root) == [1, 2, 4, 5, 3, 6, 7]


def test_flatten_root_with_two_children():
    Solution = _load("flatten_binary_tree", "二叉树展开为链表.py").Solution
    root = make_tree([1, 2, 3])
    Solution().flatten(root)
    assert flattened_values(root) == [1, 2, 3]


# -------------------------------------------------------------- 45. 三数之和

def test_three_sum_classic():
    Solution = _load("three_sum", "三数之和.py").Solution
    result = Solution().threeSum([-1, 0, 1, 2, -1, -4])
    assert normalize_triplets(result) == [[-1, -1, 2], [-1, 0, 1]]


def test_three_sum_no_solution():
    Solution = _load("three_sum", "三数之和.py").Solution
    assert Solution().threeSum([0, 1, 1]) == []
    assert Solution().threeSum([1, 2, 3]) == []


def test_three_sum_all_zero():
    Solution = _load("three_sum", "三数之和.py").Solution
    assert normalize_triplets(Solution().threeSum([0, 0, 0])) == [[0, 0, 0]]
    assert normalize_triplets(Solution().threeSum([0, 0, 0, 0])) == [[0, 0, 0]]


def test_three_sum_two_solutions():
    Solution = _load("three_sum", "三数之和.py").Solution
    result = Solution().threeSum([-2, 0, 1, 1, 2])
    assert normalize_triplets(result) == [[-2, 0, 2], [-2, 1, 1]]


def test_three_sum_minimum_size():
    Solution = _load("three_sum", "三数之和.py").Solution
    result = Solution().threeSum([-1, 0, 1])
    assert normalize_triplets(result) == [[-1, 0, 1]]


def test_three_sum_multiple_groups():
    Solution = _load("three_sum", "三数之和.py").Solution
    result = Solution().threeSum([3, -2, -1, 0, 1, 2])
    assert normalize_triplets(result) == [
        [-2, -1, 3],
        [-2, 0, 2],
        [-1, 0, 1],
    ]


def test_three_sum_empty():
    """LeetCode 保证 n >= 3；空数组返回 []。"""
    Solution = _load("three_sum", "三数之和.py").Solution
    assert Solution().threeSum([]) == []


# -------------------------------------------------------- 46. 盛最多水的容器

def test_max_area_classic():
    Solution = _load("max_area", "盛最多水的容器.py").Solution
    height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    assert Solution().maxArea(height) == 49


def test_max_area_two_lines():
    Solution = _load("max_area", "盛最多水的容器.py").Solution
    assert Solution().maxArea([1, 1]) == 1
    assert Solution().maxArea([1, 2]) == 1


def test_max_area_ends_tallest():
    Solution = _load("max_area", "盛最多水的容器.py").Solution
    assert Solution().maxArea([4, 3, 2, 1, 4]) == 16


def test_max_area_short_ends():
    Solution = _load("max_area", "盛最多水的容器.py").Solution
    assert Solution().maxArea([1, 2, 1]) == 2


def test_max_area_adjacent_tallest():
    Solution = _load("max_area", "盛最多水的容器.py").Solution
    assert Solution().maxArea([2, 3, 4, 5, 18, 17, 6]) == 17


def test_max_area_equal_heights():
    Solution = _load("max_area", "盛最多水的容器.py").Solution
    assert Solution().maxArea([1, 1, 1]) == 2


# ------------------------------------------------------ 47. K 个一组翻转链表

def test_reverse_k_group_k2():
    Solution = _load("reverse_k_group", "K 个一组翻转链表.py").Solution
    result = Solution().reverseKGroup(make_list([1, 2, 3, 4, 5]), 2)
    assert list_values(result) == [2, 1, 4, 3, 5]


def test_reverse_k_group_k3():
    Solution = _load("reverse_k_group", "K 个一组翻转链表.py").Solution
    result = Solution().reverseKGroup(make_list([1, 2, 3, 4, 5]), 3)
    assert list_values(result) == [3, 2, 1, 4, 5]


def test_reverse_k_group_k_equals_length():
    Solution = _load("reverse_k_group", "K 个一组翻转链表.py").Solution
    result = Solution().reverseKGroup(make_list([1, 2, 3]), 3)
    assert list_values(result) == [3, 2, 1]


def test_reverse_k_group_k1():
    Solution = _load("reverse_k_group", "K 个一组翻转链表.py").Solution
    result = Solution().reverseKGroup(make_list([1, 2, 3]), 1)
    assert list_values(result) == [1, 2, 3]


def test_reverse_k_group_exact_groups():
    Solution = _load("reverse_k_group", "K 个一组翻转链表.py").Solution
    result = Solution().reverseKGroup(make_list([1, 2, 3, 4]), 2)
    assert list_values(result) == [2, 1, 4, 3]


def test_reverse_k_group_remainder_untouched():
    Solution = _load("reverse_k_group", "K 个一组翻转链表.py").Solution
    result = Solution().reverseKGroup(make_list([1, 2, 3, 4]), 3)
    assert list_values(result) == [3, 2, 1, 4]


def test_reverse_k_group_shorter_than_k():
    Solution = _load("reverse_k_group", "K 个一组翻转链表.py").Solution
    result = Solution().reverseKGroup(make_list([1, 2]), 3)
    assert list_values(result) == [1, 2]


def test_reverse_k_group_empty():
    Solution = _load("reverse_k_group", "K 个一组翻转链表.py").Solution
    assert Solution().reverseKGroup(None, 2) is None


# ------------------------------------------------------------ 48. 排序链表

def test_sort_list_classic():
    Solution = _load("sort_list", "排序链表.py").Solution
    result = Solution().sortList(make_list([4, 2, 1, 3]))
    assert list_values(result) == [1, 2, 3, 4]


def test_sort_list_negative():
    Solution = _load("sort_list", "排序链表.py").Solution
    result = Solution().sortList(make_list([-1, 5, 3, 4, 0]))
    assert list_values(result) == [-1, 0, 3, 4, 5]


def test_sort_list_empty():
    Solution = _load("sort_list", "排序链表.py").Solution
    assert Solution().sortList(None) is None


def test_sort_list_single():
    Solution = _load("sort_list", "排序链表.py").Solution
    result = Solution().sortList(make_list([1]))
    assert list_values(result) == [1]


def test_sort_list_two_nodes():
    Solution = _load("sort_list", "排序链表.py").Solution
    result = Solution().sortList(make_list([2, 1]))
    assert list_values(result) == [1, 2]


def test_sort_list_already_sorted():
    Solution = _load("sort_list", "排序链表.py").Solution
    result = Solution().sortList(make_list([1, 2, 3, 4]))
    assert list_values(result) == [1, 2, 3, 4]


def test_sort_list_reverse_sorted():
    Solution = _load("sort_list", "排序链表.py").Solution
    result = Solution().sortList(make_list([5, 4, 3, 2, 1]))
    assert list_values(result) == [1, 2, 3, 4, 5]


def test_sort_list_duplicates():
    Solution = _load("sort_list", "排序链表.py").Solution
    result = Solution().sortList(make_list([3, 1, 3, 2, 1]))
    assert list_values(result) == [1, 1, 2, 3, 3]


# ---------------------------------------------------------------- 49. 打家劫舍

def test_house_robber_classic():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([1, 2, 3, 1]) == 4


def test_house_robber_classic_second():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([2, 7, 9, 3, 1]) == 12


def test_house_robber_single():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([5]) == 5


def test_house_robber_two_houses():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([2, 7]) == 7
    assert Solution().rob([7, 2]) == 7


def test_house_robber_three_houses():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([2, 7, 9]) == 11


def test_house_robber_all_equal():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([2, 2, 2, 2]) == 4


def test_house_robber_zeros():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([0, 0, 0]) == 0


def test_house_robber_increasing():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([1, 2, 3, 4, 5]) == 9


def test_house_robber_cannot_take_adjacent():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([2, 1, 1, 2]) == 4


def test_house_robber_max_constraint():
    Solution = _load("house_robber", "打家劫舍.py").Solution
    assert Solution().rob([400] * 100) == 20000


# ---------------------------------- 50. 从前序与中序遍历序列构造二叉树

def test_build_tree_classic():
    Solution = _load("build_tree",
                     "从前序与中序遍历序列构造二叉树.py").Solution
    root = Solution().buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert level_order(root) == [3, 9, 20, None, None, 15, 7]


def test_build_tree_single():
    Solution = _load("build_tree",
                     "从前序与中序遍历序列构造二叉树.py").Solution
    root = Solution().buildTree([-1], [-1])
    assert level_order(root) == [-1]


def test_build_tree_left_child_only():
    Solution = _load("build_tree",
                     "从前序与中序遍历序列构造二叉树.py").Solution
    root = Solution().buildTree([1, 2], [2, 1])
    assert level_order(root) == [1, 2]


def test_build_tree_right_child_only():
    Solution = _load("build_tree",
                     "从前序与中序遍历序列构造二叉树.py").Solution
    root = Solution().buildTree([1, 2], [1, 2])
    assert level_order(root) == [1, None, 2]


def test_build_tree_left_chain():
    Solution = _load("build_tree",
                     "从前序与中序遍历序列构造二叉树.py").Solution
    root = Solution().buildTree([1, 2, 3], [3, 2, 1])
    assert level_order(root) == [1, 2, None, 3]


def test_build_tree_right_chain():
    Solution = _load("build_tree",
                     "从前序与中序遍历序列构造二叉树.py").Solution
    root = Solution().buildTree([1, 2, 3], [1, 2, 3])
    assert level_order(root) == [1, None, 2, None, 3]


def test_build_tree_balanced():
    Solution = _load("build_tree",
                     "从前序与中序遍历序列构造二叉树.py").Solution
    root = Solution().buildTree([1, 2, 4, 5, 3, 6, 7],
                                [4, 2, 5, 1, 6, 3, 7])
    assert level_order(root) == [1, 2, 3, 4, 5, 6, 7]


def test_build_tree_arbitrary_values():
    Solution = _load("build_tree",
                     "从前序与中序遍历序列构造二叉树.py").Solution
    root = Solution().buildTree([8, 5, 9, 7, 1], [5, 8, 7, 9, 1])
    assert level_order(root) == [8, 5, 9, None, None, 7, 1]


def test_build_tree_traversals_match_input():
    Solution = _load("build_tree",
                     "从前序与中序遍历序列构造二叉树.py").Solution
    preorder = [3, 9, 20, 15, 7]
    inorder = [9, 3, 15, 20, 7]
    root = Solution().buildTree(preorder, inorder)
    assert preorder_values(root) == preorder
    assert inorder_values(root) == inorder


# ---------------------------------------------------------------- 51. 接雨水

def test_trap_classic():
    Solution = _load("trapping_rain_water", "接雨水.py").Solution
    height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    assert Solution().trap(height) == 6


def test_trap_two_walls():
    Solution = _load("trapping_rain_water", "接雨水.py").Solution
    assert Solution().trap([4, 2, 0, 3, 2, 5]) == 9


def test_trap_single_basin():
    Solution = _load("trapping_rain_water", "接雨水.py").Solution
    assert Solution().trap([2, 1, 0, 2]) == 3
    assert Solution().trap([2, 0, 2]) == 2


def test_trap_empty_and_single():
    Solution = _load("trapping_rain_water", "接雨水.py").Solution
    assert Solution().trap([]) == 0
    assert Solution().trap([1]) == 0


def test_trap_monotonic():
    Solution = _load("trapping_rain_water", "接雨水.py").Solution
    assert Solution().trap([1, 2, 3]) == 0
    assert Solution().trap([3, 2, 1]) == 0


def test_trap_last_dip():
    Solution = _load("trapping_rain_water", "接雨水.py").Solution
    assert Solution().trap([5, 4, 1, 2]) == 1


# ---------------------------------------------------- 52. 合并 K 个升序链表

def test_merge_k_lists_classic():
    Solution = _load("merge_k_lists", "合并 K 个升序链表.py").Solution
    lists = [make_list([1, 4, 5]), make_list([1, 3, 4]),
             make_list([2, 6])]
    result = Solution().mergeKLists(lists)
    assert list_values(result) == [1, 1, 2, 3, 4, 4, 5, 6]


def test_merge_k_lists_empty():
    Solution = _load("merge_k_lists", "合并 K 个升序链表.py").Solution
    assert Solution().mergeKLists([]) is None


def test_merge_k_lists_only_empty_lists():
    Solution = _load("merge_k_lists", "合并 K 个升序链表.py").Solution
    assert Solution().mergeKLists([None]) is None
    assert Solution().mergeKLists([None, None]) is None


def test_merge_k_lists_single():
    Solution = _load("merge_k_lists", "合并 K 个升序链表.py").Solution
    result = Solution().mergeKLists([make_list([1])])
    assert list_values(result) == [1]


def test_merge_k_lists_two():
    Solution = _load("merge_k_lists", "合并 K 个升序链表.py").Solution
    lists = [make_list([1, 2]), make_list([3, 4])]
    result = Solution().mergeKLists(lists)
    assert list_values(result) == [1, 2, 3, 4]


def test_merge_k_lists_uneven():
    Solution = _load("merge_k_lists", "合并 K 个升序链表.py").Solution
    lists = [make_list([5]), make_list([1, 2]), make_list([3])]
    result = Solution().mergeKLists(lists)
    assert list_values(result) == [1, 2, 3, 5]


def test_merge_k_lists_negative():
    Solution = _load("merge_k_lists", "合并 K 个升序链表.py").Solution
    lists = [make_list([-3, -1]), make_list([-2, 4]),
             make_list([0])]
    result = Solution().mergeKLists(lists)
    assert list_values(result) == [-3, -2, -1, 0, 4]


# ---------------------------------------------------------------- 53. 完全平方数

def test_num_squares_one():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    assert Solution().numSquares(1) == 1


def test_num_squares_two_and_three():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    assert Solution().numSquares(2) == 2
    assert Solution().numSquares(3) == 3


def test_num_squares_perfect_squares():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    for n in (4, 9, 16):
        assert Solution().numSquares(n) == 1


def test_num_squares_seven():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    assert Solution().numSquares(7) == 4


def test_num_squares_classic_twelve():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    assert Solution().numSquares(12) == 3


def test_num_squares_classic_thirteen():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    assert Solution().numSquares(13) == 2


def test_num_squares_forty_eight():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    assert Solution().numSquares(48) == 3


def test_num_squares_thousand():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    assert Solution().numSquares(1000) == 2


def test_num_squares_legendre_four():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    assert Solution().numSquares(9999) == 4


def test_num_squares_max_constraint():
    Solution = _load("perfect_squares", "完全平方数.py").Solution
    assert Solution().numSquares(10000) == 1


# ------------------------------------------------------------ 54. 路径总和 III

def test_path_sum_iii_classic():
    Solution = _load("path_sum_iii", "路径总和 III.py").Solution
    root = make_tree([10, 5, -3, 3, 2, None, 11, 3, -2, None, 1])
    assert Solution().pathSum(root, 8) == 3


def test_path_sum_iii_second_example():
    Solution = _load("path_sum_iii", "路径总和 III.py").Solution
    root = make_tree([5, 4, 8, 11, None, 13, 4, 7, 2,
                      None, None, 5, 1])
    assert Solution().pathSum(root, 22) == 3


def test_path_sum_iii_empty():
    Solution = _load("path_sum_iii", "路径总和 III.py").Solution
    assert Solution().pathSum(None, 0) == 0


def test_path_sum_iii_single():
    Solution = _load("path_sum_iii", "路径总和 III.py").Solution
    assert Solution().pathSum(make_tree([1]), 1) == 1
    assert Solution().pathSum(make_tree([1]), 0) == 0


def test_path_sum_iii_negative_and_zero():
    Solution = _load("path_sum_iii", "路径总和 III.py").Solution
    root = make_tree([1, -1, 0])
    assert Solution().pathSum(root, 0) == 2


def test_path_sum_iii_repeated_zero():
    Solution = _load("path_sum_iii", "路径总和 III.py").Solution
    root = make_tree([0, 1, 1])
    assert Solution().pathSum(root, 1) == 4


def test_path_sum_iii_negative_target():
    Solution = _load("path_sum_iii", "路径总和 III.py").Solution
    assert Solution().pathSum(make_tree([-3]), -3) == 1


# ---------------------------------------------------------------- 55. 零钱兑换

def test_coin_change_classic():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([1, 2, 5], 11) == 3


def test_coin_change_unreachable():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([2], 3) == -1


def test_coin_change_zero_amount():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([1], 0) == 0


def test_coin_change_single_coin():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([1], 1) == 1
    assert Solution().coinChange([5], 5) == 1


def test_coin_change_coins_too_large():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([2, 5], 3) == -1


def test_coin_change_repeated_coin():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([2, 5], 4) == 2


def test_coin_change_greedy_counterexample():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([1, 3, 4], 6) == 2


def test_coin_change_large_example():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([186, 419, 83, 408], 6249) == 20


def test_coin_change_max_constraint():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([1], 10000) == 10000


def test_coin_change_empty_coins():
    Solution = _load("coin_change", "零钱兑换.py").Solution
    assert Solution().coinChange([], 5) == -1


# ------------------------------------------------ 56. 二叉树的最近公共祖先

def test_lca_classic():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    p, q = tree_find(root, 5), tree_find(root, 1)
    assert Solution().lowestCommonAncestor(root, p, q).val == 3


def test_lca_ancestor():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    p, q = tree_find(root, 5), tree_find(root, 4)
    assert Solution().lowestCommonAncestor(root, p, q).val == 5


def test_lca_two_nodes():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([1, 2])
    p, q = tree_find(root, 1), tree_find(root, 2)
    assert Solution().lowestCommonAncestor(root, p, q) is root


def test_lca_siblings():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([1, 2, 3])
    p, q = tree_find(root, 2), tree_find(root, 3)
    assert Solution().lowestCommonAncestor(root, p, q) is root


def test_lca_same_left_subtree():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    p, q = tree_find(root, 6), tree_find(root, 4)
    assert Solution().lowestCommonAncestor(root, p, q).val == 5


def test_lca_same_right_subtree():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    p, q = tree_find(root, 0), tree_find(root, 8)
    assert Solution().lowestCommonAncestor(root, p, q).val == 1


def test_lca_under_inner_node():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    p, q = tree_find(root, 7), tree_find(root, 4)
    assert Solution().lowestCommonAncestor(root, p, q).val == 2


def test_lca_cross_branches():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    p, q = tree_find(root, 6), tree_find(root, 8)
    assert Solution().lowestCommonAncestor(root, p, q).val == 3


def test_lca_left_chain():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([1, 2, None, 3])
    p, q = tree_find(root, 2), tree_find(root, 3)
    assert Solution().lowestCommonAncestor(root, p, q).val == 2


def test_lca_right_chain():
    Solution = _load("lca", "二叉树的最近公共祖先.py").Solution
    root = make_tree([1, None, 2, None, 3])
    p, q = tree_find(root, 1), tree_find(root, 3)
    assert Solution().lowestCommonAncestor(root, p, q) is root


# ------------------------------------------------------------ 57. 最小覆盖子串

def test_min_window_classic():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("ADOBECODEBANC", "ABC") == "BANC"


def test_min_window_single_char():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("a", "a") == "a"


def test_min_window_not_enough_chars():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("a", "aa") == ""


def test_min_window_single_substring():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("ab", "b") == "b"


def test_min_window_duplicate_chars():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("aa", "aa") == "aa"


def test_min_window_order_does_not_matter():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("abc", "cba") == "abc"


def test_min_window_t_longer_than_s():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("ab", "abc") == ""


def test_min_window_shrink_left():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("bba", "ab") == "ba"


def test_min_window_repeated_chars():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("aaabbbccc", "abc") == "abbbc"


def test_min_window_long_case():
    Solution = _load("min_window", "最小覆盖子串.py").Solution
    assert Solution().minWindow("cabwefgewcwaefgcf", "cae") == "cwae"


# ---------------------------------------------------------------- 58. LRU 缓存

def test_lru_cache_leetcode_example():
    LRUCache = _load("lru_cache", "LRU 缓存.py").LRUCache
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) == -1
    cache.put(4, 4)
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4


def test_lru_cache_capacity_one():
    LRUCache = _load("lru_cache", "LRU 缓存.py").LRUCache
    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == -1
    assert cache.get(2) == 2


def test_lru_cache_update_existing():
    LRUCache = _load("lru_cache", "LRU 缓存.py").LRUCache
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    assert cache.get(1) == 10
    cache.put(3, 3)
    assert cache.get(2) == -1
    assert cache.get(1) == 10


def test_lru_cache_get_refreshes_recency():
    LRUCache = _load("lru_cache", "LRU 缓存.py").LRUCache
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1       # 1 变成最近使用
    cache.put(3, 3)                # 应淘汰 2
    assert cache.get(1) == 1
    assert cache.get(2) == -1


def test_lru_cache_missing_key():
    LRUCache = _load("lru_cache", "LRU 缓存.py").LRUCache
    cache = LRUCache(2)
    assert cache.get(99) == -1


def test_lru_cache_repeated_put_same_key():
    LRUCache = _load("lru_cache", "LRU 缓存.py").LRUCache
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(1, 2)
    cache.put(2, 2)
    assert cache.get(1) == 2
    assert cache.get(2) == 2
    cache.put(3, 3)
    assert cache.get(1) == -1


# ------------------------------------------------------------------ 59. 全排列

def test_permute_classic():
    Solution = _load("permutations", "全排列.py").Solution
    result = Solution().permute([1, 2, 3])
    expected = [
        [1, 2, 3], [1, 3, 2],
        [2, 1, 3], [2, 3, 1],
        [3, 1, 2], [3, 2, 1],
    ]
    assert sorted(result) == sorted(expected)


def test_permute_two_elements():
    Solution = _load("permutations", "全排列.py").Solution
    assert sorted(Solution().permute([0, 1])) == [[0, 1], [1, 0]]


def test_permute_single():
    Solution = _load("permutations", "全排列.py").Solution
    assert Solution().permute([1]) == [[1]]


def test_permute_empty():
    Solution = _load("permutations", "全排列.py").Solution
    assert Solution().permute([]) == [[]]


def test_permute_with_negative():
    Solution = _load("permutations", "全排列.py").Solution
    result = Solution().permute([-1, 0, 1])
    assert len(result) == 6
    assert len({tuple(p) for p in result}) == 6
    assert all(sorted(p) == [-1, 0, 1] for p in result)


def test_permute_four_and_no_mutation():
    """4! = 24 个互异排列，且不修改原输入数组，结果间不共享列表引用。"""
    Solution = _load("permutations", "全排列.py").Solution
    nums = [1, 2, 3, 4]
    result = Solution().permute(nums)
    assert nums == [1, 2, 3, 4]
    assert len(result) == 24
    assert len({tuple(p) for p in result}) == 24
    assert all(sorted(p) == [1, 2, 3, 4] for p in result)
    assert len({id(p) for p in result}) == 24


# ---------------------------------------------------------------- 60. 跳跃游戏

def test_can_jump_classic_true():
    Solution = _load("jump_game", "跳跃游戏.py").Solution
    assert Solution().canJump([2, 3, 1, 1, 4]) is True


def test_can_jump_classic_false():
    Solution = _load("jump_game", "跳跃游戏.py").Solution
    assert Solution().canJump([3, 2, 1, 0, 4]) is False


def test_can_jump_single_zero():
    Solution = _load("jump_game", "跳跃游戏.py").Solution
    assert Solution().canJump([0]) is True


def test_can_jump_single_positive():
    Solution = _load("jump_game", "跳跃游戏.py").Solution
    assert Solution().canJump([5]) is True


def test_can_jump_stuck_at_start():
    Solution = _load("jump_game", "跳跃游戏.py").Solution
    assert Solution().canJump([0, 1]) is False
    assert Solution().canJump([0, 2, 3]) is False


def test_can_jump_skip_over_zero():
    Solution = _load("jump_game", "跳跃游戏.py").Solution
    assert Solution().canJump([2, 0, 0]) is True
    assert Solution().canJump([2, 5, 0, 0]) is True


def test_can_jump_all_ones():
    Solution = _load("jump_game", "跳跃游戏.py").Solution
    assert Solution().canJump([1, 1, 1, 1, 1]) is True


def test_can_jump_large_first_step():
    Solution = _load("jump_game", "跳跃游戏.py").Solution
    assert Solution().canJump([10, 0, 0, 0, 0]) is True


# -------------------------------------------------------- 61. 二叉树中的最大路径和

def test_max_path_sum_classic_one():
    Solution = _load("max_path_sum", "二叉树中的最大路径和.py").Solution
    assert Solution().maxPathSum(make_tree([1, 2, 3])) == 6


def test_max_path_sum_classic_two():
    Solution = _load("max_path_sum", "二叉树中的最大路径和.py").Solution
    root = make_tree([-10, 9, 20, None, None, 15, 7])
    assert Solution().maxPathSum(root) == 42


def test_max_path_sum_single_node():
    Solution = _load("max_path_sum", "二叉树中的最大路径和.py").Solution
    assert Solution().maxPathSum(make_tree([5])) == 5
    assert Solution().maxPathSum(make_tree([-3])) == -3


def test_max_path_sum_all_negative():
    Solution = _load("max_path_sum", "二叉树中的最大路径和.py").Solution
    assert Solution().maxPathSum(make_tree([-10, -20, -30, -5])) == -5


def test_max_path_sum_drop_negative_branch():
    Solution = _load("max_path_sum", "二叉树中的最大路径和.py").Solution
    assert Solution().maxPathSum(make_tree([2, -1])) == 2
    assert Solution().maxPathSum(make_tree([1, -2, 3])) == 4


def test_max_path_sum_negative_bridge():
    Solution = _load("max_path_sum", "二叉树中的最大路径和.py").Solution
    assert Solution().maxPathSum(make_tree([-1, 5, 4])) == 8


def test_max_path_sum_cross_subtrees():
    Solution = _load("max_path_sum", "二叉树中的最大路径和.py").Solution
    root = make_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
    assert Solution().maxPathSum(root) == 48


def test_max_path_sum_chain():
    Solution = _load("max_path_sum", "二叉树中的最大路径和.py").Solution
    assert Solution().maxPathSum(make_tree([1, 2, None, 3, None, 4])) == 10


# -------------------------------------------------------------------- 62. 子集

def _normalize_subsets(subsets):
    return sorted(sorted(s) for s in subsets)


def test_subsets_classic():
    Solution = _load("subsets", "子集.py").Solution
    result = Solution().subsets([1, 2, 3])
    expected = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    assert _normalize_subsets(result) == _normalize_subsets(expected)


def test_subsets_single():
    Solution = _load("subsets", "子集.py").Solution
    assert _normalize_subsets(Solution().subsets([0])) == [[], [0]]


def test_subsets_empty():
    Solution = _load("subsets", "子集.py").Solution
    assert Solution().subsets([]) == [[]]


def test_subsets_two_elements():
    Solution = _load("subsets", "子集.py").Solution
    assert _normalize_subsets(Solution().subsets([1, 2])) == [
        [], [1], [1, 2], [2]
    ]


def test_subsets_with_negative():
    Solution = _load("subsets", "子集.py").Solution
    result = Solution().subsets([-1, 0, 2])
    assert len(result) == 8
    assert len({tuple(sorted(s)) for s in result}) == 8
    assert all(set(s).issubset({-1, 0, 2}) for s in result)


def test_subsets_four_elements():
    Solution = _load("subsets", "子集.py").Solution
    result = Solution().subsets([1, 2, 3, 4])
    assert len(result) == 16
    assert len({tuple(sorted(s)) for s in result}) == 16


def test_subsets_no_mutation_and_distinct_refs():
    Solution = _load("subsets", "子集.py").Solution
    nums = [1, 2, 3]
    result = Solution().subsets(nums)
    assert nums == [1, 2, 3]
    assert len({id(s) for s in result}) == 8


# ------------------------------------------------------------ 63. 最长递增子序列

def test_lis_classic_one():
    Solution = _load("lis", "最长递增子序列.py").Solution
    assert Solution().lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4


def test_lis_classic_two():
    Solution = _load("lis", "最长递增子序列.py").Solution
    assert Solution().lengthOfLIS([0, 1, 0, 3, 2, 3]) == 4


def test_lis_all_equal():
    Solution = _load("lis", "最长递增子序列.py").Solution
    assert Solution().lengthOfLIS([7, 7, 7, 7, 7, 7, 7]) == 1


def test_lis_single():
    Solution = _load("lis", "最长递增子序列.py").Solution
    assert Solution().lengthOfLIS([42]) == 1


def test_lis_strictly_increasing():
    Solution = _load("lis", "最长递增子序列.py").Solution
    assert Solution().lengthOfLIS([1, 2, 3, 4, 5]) == 5


def test_lis_strictly_decreasing():
    Solution = _load("lis", "最长递增子序列.py").Solution
    assert Solution().lengthOfLIS([5, 4, 3, 2, 1]) == 1


def test_lis_greedy_append_trap():
    Solution = _load("lis", "最长递增子序列.py").Solution
    assert Solution().lengthOfLIS([1, 10, 2, 3, 4]) == 4


def test_lis_with_negatives():
    Solution = _load("lis", "最长递增子序列.py").Solution
    assert Solution().lengthOfLIS([-5, -2, -3, 0, -1, 4]) == 4


# -------------------------------------------------------- 64. 电话号码的字母组合

def test_letter_combinations_classic():
    Solution = _load("letter_combinations", "电话号码的字母组合.py").Solution
    result = Solution().letterCombinations("23")
    assert sorted(result) == [
        "ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"
    ]


def test_letter_combinations_single_three():
    Solution = _load("letter_combinations", "电话号码的字母组合.py").Solution
    assert sorted(Solution().letterCombinations("2")) == ["a", "b", "c"]


def test_letter_combinations_single_four():
    Solution = _load("letter_combinations", "电话号码的字母组合.py").Solution
    assert sorted(Solution().letterCombinations("7")) == ["p", "q", "r", "s"]
    assert sorted(Solution().letterCombinations("9")) == ["w", "x", "y", "z"]


def test_letter_combinations_repeated_digit():
    Solution = _load("letter_combinations", "电话号码的字母组合.py").Solution
    assert sorted(Solution().letterCombinations("22")) == [
        "aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"
    ]


def test_letter_combinations_four_letter_pair():
    Solution = _load("letter_combinations", "电话号码的字母组合.py").Solution
    result = Solution().letterCombinations("79")
    assert len(result) == 16
    assert len(set(result)) == 16
    assert "pw" in result and "sz" in result


def test_letter_combinations_three_digits():
    Solution = _load("letter_combinations", "电话号码的字母组合.py").Solution
    result = Solution().letterCombinations("234")
    assert len(result) == 27
    assert len(set(result)) == 27
    assert all(len(s) == 3 for s in result)


def test_letter_combinations_max_length():
    Solution = _load("letter_combinations", "电话号码的字母组合.py").Solution
    result = Solution().letterCombinations("2379")
    assert len(result) == 144
    assert len(set(result)) == 144
    assert all(len(s) == 4 for s in result)


# ---------------------------------------------------------------- 65. 单词拆分

def test_word_break_classic():
    Solution = _load("word_break", "单词拆分.py").Solution
    assert Solution().wordBreak("leetcode", ["leet", "code"]) is True


def test_word_break_reuse_word():
    """字典中的单词允许重复使用。"""
    Solution = _load("word_break", "单词拆分.py").Solution
    assert Solution().wordBreak("applepenapple", ["apple", "pen"]) is True


def test_word_break_false_branching():
    Solution = _load("word_break", "单词拆分.py").Solution
    assert Solution().wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False


def test_word_break_single_char():
    Solution = _load("word_break", "单词拆分.py").Solution
    assert Solution().wordBreak("a", ["a"]) is True
    assert Solution().wordBreak("a", ["b"]) is False


def test_word_break_backtrack_over_greedy():
    """贪心选最长前缀 'car' 会失败，必须回溯改选 'ca' + 'rs'。"""
    Solution = _load("word_break", "单词拆分.py").Solution
    assert Solution().wordBreak("cars", ["car", "ca", "rs"]) is True


def test_word_break_memo_stress():
    """指数级重叠子问题压测，验证记忆化生效。"""
    Solution = _load("word_break", "单词拆分.py").Solution
    assert Solution().wordBreak("a" * 30 + "b", ["a", "aa", "aaa", "aaaa", "aaaaa"]) is False


# ---------------------------------------------------------------- 66. 岛屿数量

def test_num_islands_single_large():
    Solution = _load("num_islands", "岛屿数量.py").Solution
    grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
    ]
    assert Solution().numIslands(grid) == 1


def test_num_islands_three_islands():
    Solution = _load("num_islands", "岛屿数量.py").Solution
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert Solution().numIslands(grid) == 3


def test_num_islands_all_water_and_all_land():
    Solution = _load("num_islands", "岛屿数量.py").Solution
    assert Solution().numIslands([["0", "0"], ["0", "0"]]) == 0
    assert Solution().numIslands([["1", "1"], ["1", "1"]]) == 1


def test_num_islands_single_cell():
    Solution = _load("num_islands", "岛屿数量.py").Solution
    assert Solution().numIslands([["1"]]) == 1
    assert Solution().numIslands([["0"]]) == 0


def test_num_islands_diagonal_not_connected():
    """斜向相邻不算连通，3x3 棋盘格应有 5 座独立岛屿。"""
    Solution = _load("num_islands", "岛屿数量.py").Solution
    grid = [
        ["1", "0", "1"],
        ["0", "1", "0"],
        ["1", "0", "1"],
    ]
    assert Solution().numIslands(grid) == 5


def test_num_islands_does_not_mutate_input():
    Solution = _load("num_islands", "岛屿数量.py").Solution
    grid = [
        ["1", "0", "1"],
        ["1", "0", "0"],
    ]
    snapshot = [row[:] for row in grid]
    assert Solution().numIslands(grid) == 2
    assert grid == snapshot


# -------------------------------------------------------------- 67. 跳跃游戏 II

def test_jump_ii_classic_one():
    Solution = _load("jump_game_ii", "跳跃游戏 II.py").Solution
    assert Solution().jump([2, 3, 1, 1, 4]) == 2


def test_jump_ii_classic_two():
    Solution = _load("jump_game_ii", "跳跃游戏 II.py").Solution
    assert Solution().jump([2, 3, 0, 1, 4]) == 2


def test_jump_ii_single_element():
    Solution = _load("jump_game_ii", "跳跃游戏 II.py").Solution
    assert Solution().jump([0]) == 0
    assert Solution().jump([5]) == 0


def test_jump_ii_two_elements():
    Solution = _load("jump_game_ii", "跳跃游戏 II.py").Solution
    assert Solution().jump([1, 2]) == 1
    assert Solution().jump([2, 1]) == 1


def test_jump_ii_all_ones():
    Solution = _load("jump_game_ii", "跳跃游戏 II.py").Solution
    assert Solution().jump([1, 1, 1, 1]) == 3


def test_jump_ii_large_first_step():
    Solution = _load("jump_game_ii", "跳跃游戏 II.py").Solution
    assert Solution().jump([10, 0, 0, 0, 0]) == 1


def test_jump_ii_exact_landing_no_extra_jump():
    """边界恰好落在终点下标 len(nums) - 1 时，不能多算一次跳跃。"""
    Solution = _load("jump_game_ii", "跳跃游戏 II.py").Solution
    assert Solution().jump([1, 2, 1, 1, 1]) == 3


# ------------------------------------------------------------ 68. 乘积最大子数组

def test_max_product_classic_one():
    Solution = _load("max_product", "乘积最大子数组.py").Solution
    assert Solution().maxProduct([2, 3, -2, 4]) == 6


def test_max_product_classic_zero_split():
    """0 分隔两个负数，不能跨过 0 拼接成 [-2, -1]。"""
    Solution = _load("max_product", "乘积最大子数组.py").Solution
    assert Solution().maxProduct([-2, 0, -1]) == 0


def test_max_product_single_element():
    Solution = _load("max_product", "乘积最大子数组.py").Solution
    assert Solution().maxProduct([-2]) == -2
    assert Solution().maxProduct([5]) == 5


def test_max_product_double_negative_flip():
    """偶数个负数负负得正，需要靠 num_min 翻盘。"""
    Solution = _load("max_product", "乘积最大子数组.py").Solution
    assert Solution().maxProduct([-2, 3, -4]) == 24


def test_max_product_leading_zero():
    Solution = _load("max_product", "乘积最大子数组.py").Solution
    assert Solution().maxProduct([0, 2]) == 2


def test_max_product_all_negatives():
    Solution = _load("max_product", "乘积最大子数组.py").Solution
    assert Solution().maxProduct([-1, -2, -9, -6]) == 108
    assert Solution().maxProduct([-1, -2, -3]) == 6


def test_max_product_large_linear_time():
    """长数组压测，验证 O(n) 复杂度不会超时。"""
    Solution = _load("max_product", "乘积最大子数组.py").Solution
    assert Solution().maxProduct([1] * 20000) == 1


# ------------------------------------------------------------ 69. 腐烂的橘子

def test_rotting_oranges_classic_four_minutes():
    Solution = _load("rotting_oranges", "腐烂的橘子.py").Solution
    assert Solution().orangesRotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4


def test_rotting_oranges_unreachable_fresh():
    """左下角新鲜橘子被 0 隔开，永远不会腐烂。"""
    Solution = _load("rotting_oranges", "腐烂的橘子.py").Solution
    assert Solution().orangesRotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1


def test_rotting_oranges_no_fresh_oranges():
    """初始已没有新鲜橘子时直接返回 0。"""
    Solution = _load("rotting_oranges", "腐烂的橘子.py").Solution
    assert Solution().orangesRotting([[0, 2]]) == 0
    assert Solution().orangesRotting([[2, 2], [2, 2]]) == 0


def test_rotting_oranges_all_empty_grid():
    """网格中没有任何橘子时返回 0。"""
    Solution = _load("rotting_oranges", "腐烂的橘子.py").Solution
    assert Solution().orangesRotting([[0]]) == 0
    assert Solution().orangesRotting([[0, 0], [0, 0]]) == 0


def test_rotting_oranges_no_rotten_source():
    """只有新鲜橘子而无腐烂源时返回 -1。"""
    Solution = _load("rotting_oranges", "腐烂的橘子.py").Solution
    assert Solution().orangesRotting([[1]]) == -1
    assert Solution().orangesRotting([[1, 1, 0], [0, 1, 1]]) == -1


def test_rotting_oranges_multi_source_simultaneous():
    """多个腐烂橘子并行扩散并在中间汇合，不能重复计数。"""
    Solution = _load("rotting_oranges", "腐烂的橘子.py").Solution
    assert Solution().orangesRotting([[2, 1, 1, 1, 2]]) == 2
    assert Solution().orangesRotting([[2, 1, 1], [1, 1, 1], [1, 1, 2]]) == 2


def test_rotting_oranges_non_square_single_row_col():
    """单行与单列非方阵，验证行/列边界判断不混用。"""
    Solution = _load("rotting_oranges", "腐烂的橘子.py").Solution
    assert Solution().orangesRotting([[2, 1, 1, 1]]) == 3
    assert Solution().orangesRotting([[2], [1], [1]]) == 2


def test_rotting_oranges_isolated_fresh_component():
    """一侧连通块完全腐烂，另一侧孤立新鲜橘子无法触达。"""
    Solution = _load("rotting_oranges", "腐烂的橘子.py").Solution
    assert Solution().orangesRotting([[2, 1, 0, 1], [1, 1, 0, 1]]) == -1


# ---------------------------------------------------------------- 70. 组合总和

def test_combination_sum_classic_one():
    Solution = _load("combination_sum", "组合总和.py").Solution
    result = Solution().combinationSum([2, 3, 6, 7], 7)
    assert normalize_groups(result) == [[2, 2, 3], [7]]


def test_combination_sum_classic_two():
    Solution = _load("combination_sum", "组合总和.py").Solution
    result = Solution().combinationSum([2, 3, 5], 8)
    assert normalize_groups(result) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]


def test_combination_sum_no_solution():
    Solution = _load("combination_sum", "组合总和.py").Solution
    assert Solution().combinationSum([2], 1) == []


def test_combination_sum_single_exact_match():
    Solution = _load("combination_sum", "组合总和.py").Solution
    assert Solution().combinationSum([7], 7) == [[7]]


def test_combination_sum_unsorted_candidates():
    """乱序候选数组也能正确生成无重复组合。"""
    Solution = _load("combination_sum", "组合总和.py").Solution
    result = Solution().combinationSum([8, 7, 4, 3], 11)
    assert normalize_groups(result) == [[3, 4, 4], [3, 8], [4, 7]]


def test_combination_sum_repeated_no_duplicate_perms():
    """同一数字可重复选取多次，但结果中不能出现顺序不同的重复组合，且不共享引用。"""
    Solution = _load("combination_sum", "组合总和.py").Solution
    result = Solution().combinationSum([2, 3], 6)
    assert normalize_groups(result) == [[2, 2, 2], [3, 3]]
    assert len({id(group) for group in result}) == len(result)


# -------------------------------------------------------------- 71. 划分字母区间

def test_partition_labels_classic_one():
    Solution = _load("partition_labels", "划分字母区间.py").Solution
    assert Solution().partitionLabels("ababcbacadefegdehijhklij") == [9, 7, 8]


def test_partition_labels_classic_two():
    Solution = _load("partition_labels", "划分字母区间.py").Solution
    assert Solution().partitionLabels("eccbbbbdec") == [10]


def test_partition_labels_single_char():
    Solution = _load("partition_labels", "划分字母区间.py").Solution
    assert Solution().partitionLabels("a") == [1]


def test_partition_labels_all_unique():
    Solution = _load("partition_labels", "划分字母区间.py").Solution
    assert Solution().partitionLabels("abcdef") == [1, 1, 1, 1, 1, 1]


def test_partition_labels_all_same():
    Solution = _load("partition_labels", "划分字母区间.py").Solution
    assert Solution().partitionLabels("aaaaa") == [5]


def test_partition_labels_chain_extension():
    """中途字符多次向后拉长当前片段右边界。"""
    Solution = _load("partition_labels", "划分字母区间.py").Solution
    assert Solution().partitionLabels("abccaddbeffe") == [8, 4]


def test_partition_labels_repeated_pairs():
    Solution = _load("partition_labels", "划分字母区间.py").Solution
    assert Solution().partitionLabels("aabbcc") == [2, 2, 2]


def test_partition_labels_empty():
    Solution = _load("partition_labels", "划分字母区间.py").Solution
    assert Solution().partitionLabels("") == []


# -------------------------------------------------------------- 72. 分割等和子集

def test_can_partition_classic_true():
    Solution = _load("partition_equal_subset_sum", "分割等和子集.py").Solution
    assert Solution().canPartition([1, 5, 11, 5]) is True


def test_can_partition_classic_false_odd_sum():
    Solution = _load("partition_equal_subset_sum", "分割等和子集.py").Solution
    assert Solution().canPartition([1, 2, 3, 5]) is False


def test_can_partition_no_reuse_same_element():
    """0-1 背包核心陷阱：若允许同一元素复用，[1, 2, 5] 会误判成 True。"""
    Solution = _load("partition_equal_subset_sum", "分割等和子集.py").Solution
    assert Solution().canPartition([1, 2, 5]) is False


def test_can_partition_single_element():
    Solution = _load("partition_equal_subset_sum", "分割等和子集.py").Solution
    assert Solution().canPartition([1]) is False
    assert Solution().canPartition([2]) is False


def test_can_partition_two_equal_elements():
    Solution = _load("partition_equal_subset_sum", "分割等和子集.py").Solution
    assert Solution().canPartition([100, 100]) is True


def test_can_partition_even_sum_unreachable():
    """总和为偶数 12，但任何子集都凑不出 6。"""
    Solution = _load("partition_equal_subset_sum", "分割等和子集.py").Solution
    assert Solution().canPartition([2, 2, 3, 5]) is False


def test_can_partition_larger_array():
    Solution = _load("partition_equal_subset_sum", "分割等和子集.py").Solution
    assert Solution().canPartition([1, 2, 3, 4, 5, 6, 7]) is True
    assert Solution().canPartition([1] * 100) is True


# -------------------------------------------------------------- 73. 搜索插入位置

def test_search_insert_found():
    Solution = _load("search_insert", "搜索插入位置.py").Solution
    assert Solution().searchInsert([1, 3, 5, 6], 5) == 2
    assert Solution().searchInsert([1, 3, 5, 6], 1) == 0
    assert Solution().searchInsert([1, 3, 5, 6], 6) == 3


def test_search_insert_middle():
    Solution = _load("search_insert", "搜索插入位置.py").Solution
    assert Solution().searchInsert([1, 3, 5, 6], 2) == 1
    assert Solution().searchInsert([1, 3, 5, 6], 4) == 2


def test_search_insert_at_end():
    Solution = _load("search_insert", "搜索插入位置.py").Solution
    assert Solution().searchInsert([1, 3, 5, 6], 7) == 4


def test_search_insert_at_beginning():
    """target 小于全部元素时触发 right == -1，应插入索引 0。"""
    Solution = _load("search_insert", "搜索插入位置.py").Solution
    assert Solution().searchInsert([1, 3, 5, 6], 0) == 0


def test_search_insert_single_element():
    Solution = _load("search_insert", "搜索插入位置.py").Solution
    assert Solution().searchInsert([1], 0) == 0
    assert Solution().searchInsert([1], 1) == 0
    assert Solution().searchInsert([1], 2) == 1


def test_search_insert_empty():
    Solution = _load("search_insert", "搜索插入位置.py").Solution
    assert Solution().searchInsert([], 5) == 0


def test_search_insert_with_negatives():
    Solution = _load("search_insert", "搜索插入位置.py").Solution
    assert Solution().searchInsert([-5, -2, 0, 4], -3) == 1
    assert Solution().searchInsert([-5, -2, 0, 4], -5) == 0
    assert Solution().searchInsert([-5, -2, 0, 4], -10) == 0


# ---------------------------------------------------------------- 74. 括号生成

def _is_valid_parens(s):
    balance = 0
    for ch in s:
        balance += 1 if ch == "(" else -1
        if balance < 0:
            return False
    return balance == 0


def test_generate_parenthesis_n1():
    Solution = _load("generate_parentheses", "括号生成.py").Solution
    assert Solution().generateParenthesis(1) == ["()"]


def test_generate_parenthesis_n2():
    Solution = _load("generate_parentheses", "括号生成.py").Solution
    assert sorted(Solution().generateParenthesis(2)) == ["(())", "()()"]


def test_generate_parenthesis_n3():
    Solution = _load("generate_parentheses", "括号生成.py").Solution
    assert sorted(Solution().generateParenthesis(3)) == [
        "((()))", "(()())", "(())()", "()(())", "()()()"
    ]


def test_generate_parenthesis_n4_catalan():
    """n=4 对应卡特兰数 C_4 = 14，验证无重复、长度正确且全部有效。"""
    Solution = _load("generate_parentheses", "括号生成.py").Solution
    result = Solution().generateParenthesis(4)
    assert len(result) == 14
    assert len(set(result)) == 14
    assert all(len(s) == 8 and _is_valid_parens(s) for s in result)


def test_generate_parenthesis_n5_catalan():
    """n=5 对应卡特兰数 C_5 = 42。"""
    Solution = _load("generate_parentheses", "括号生成.py").Solution
    result = Solution().generateParenthesis(5)
    assert len(result) == 42
    assert len(set(result)) == 42
    assert all(len(s) == 10 and _is_valid_parens(s) for s in result)


def test_generate_parenthesis_n0():
    Solution = _load("generate_parentheses", "括号生成.py").Solution
    assert Solution().generateParenthesis(0) == [""]


# ---------------------------------------------------------------- 75. 矩阵置零

def test_set_zeroes_classic_one():
    Solution = _load("set_matrix_zeroes", "矩阵置零.py").Solution
    matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    Solution().setZeroes(matrix)
    assert matrix == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]


def test_set_zeroes_classic_two():
    Solution = _load("set_matrix_zeroes", "矩阵置零.py").Solution
    matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    Solution().setZeroes(matrix)
    assert matrix == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]


def test_set_zeroes_first_row_only():
    """首行含 0 但首列不含 0，验证 matrix[0][0] 被改写后不会误触 col0。"""
    Solution = _load("set_matrix_zeroes", "矩阵置零.py").Solution
    matrix = [[1, 0, 3], [4, 5, 6]]
    Solution().setZeroes(matrix)
    assert matrix == [[0, 0, 0], [4, 0, 6]]


def test_set_zeroes_first_col_only():
    """首列含 0 但首行不含 0，验证不会误触 row0。"""
    Solution = _load("set_matrix_zeroes", "矩阵置零.py").Solution
    matrix = [[1, 2], [0, 4], [5, 6]]
    Solution().setZeroes(matrix)
    assert matrix == [[0, 2], [0, 0], [0, 6]]


def test_set_zeroes_single_dimensions():
    Solution = _load("set_matrix_zeroes", "矩阵置零.py").Solution
    m1 = [[1, 0, 1]]
    Solution().setZeroes(m1)
    assert m1 == [[0, 0, 0]]

    m2 = [[1], [0], [1]]
    Solution().setZeroes(m2)
    assert m2 == [[0], [0], [0]]

    m3 = [[0]]
    Solution().setZeroes(m3)
    assert m3 == [[0]]

    m4 = [[7]]
    Solution().setZeroes(m4)
    assert m4 == [[7]]


def test_set_zeroes_no_zero():
    Solution = _load("set_matrix_zeroes", "矩阵置零.py").Solution
    matrix = [[1, 2], [3, 4]]
    Solution().setZeroes(matrix)
    assert matrix == [[1, 2], [3, 4]]


def test_set_zeroes_negative_and_in_place():
    Solution = _load("set_matrix_zeroes", "矩阵置零.py").Solution
    matrix = [[-1, -2, 0], [3, -4, 5]]
    ref = matrix
    ret = Solution().setZeroes(matrix)
    assert ret is None
    assert matrix is ref
    assert matrix == [[0, 0, 0], [3, -4, 0]]


# -------------------------------------------------------------- 76. 最长有效括号

def test_longest_valid_parentheses_classic_one():
    Solution = _load("longest_valid_parens", "最长有效括号.py").Solution
    assert Solution().longestValidParentheses("(()") == 2


def test_longest_valid_parentheses_classic_two():
    Solution = _load("longest_valid_parens", "最长有效括号.py").Solution
    assert Solution().longestValidParentheses(")()())") == 4


def test_longest_valid_parentheses_empty():
    Solution = _load("longest_valid_parens", "最长有效括号.py").Solution
    assert Solution().longestValidParentheses("") == 0


def test_longest_valid_parentheses_all_valid():
    Solution = _load("longest_valid_parens", "最长有效括号.py").Solution
    assert Solution().longestValidParentheses("()(())") == 6
    assert Solution().longestValidParentheses("((()))") == 6


def test_longest_valid_parentheses_separated_by_left():
    """未匹配的 '(' 隔断前后两段有效括号，不能错误拼接。"""
    Solution = _load("longest_valid_parens", "最长有效括号.py").Solution
    assert Solution().longestValidParentheses("()(()") == 2


def test_longest_valid_parentheses_no_valid():
    Solution = _load("longest_valid_parens", "最长有效括号.py").Solution
    assert Solution().longestValidParentheses("((((") == 0
    assert Solution().longestValidParentheses("))))") == 0
    assert Solution().longestValidParentheses(")(") == 0


def test_longest_valid_parentheses_leading_right():
    Solution = _load("longest_valid_parens", "最长有效括号.py").Solution
    assert Solution().longestValidParentheses(")(()())") == 6


def test_longest_valid_parentheses_nested_and_concat():
    Solution = _load("longest_valid_parens", "最长有效括号.py").Solution
    assert Solution().longestValidParentheses("(()(((()") == 2
    assert Solution().longestValidParentheses("()()(()())") == 10


# -------------------------------------------------------- 77. 数组中的第K个最大元素

def test_kth_largest_classic_one():
    Solution = _load("kth_largest", "数组中的第K个最大元素.py").Solution
    assert Solution().findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5


def test_kth_largest_classic_with_duplicates():
    """含重复元素时按排序后的第 k 大计数，不能去重。"""
    Solution = _load("kth_largest", "数组中的第K个最大元素.py").Solution
    assert Solution().findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_kth_largest_single_element():
    Solution = _load("kth_largest", "数组中的第K个最大元素.py").Solution
    assert Solution().findKthLargest([1], 1) == 1


def test_kth_largest_extremes_k1_and_kn():
    Solution = _load("kth_largest", "数组中的第K个最大元素.py").Solution
    assert Solution().findKthLargest([3, 1, 2], 1) == 3
    assert Solution().findKthLargest([3, 1, 2], 3) == 1


def test_kth_largest_all_negatives():
    Solution = _load("kth_largest", "数组中的第K个最大元素.py").Solution
    assert Solution().findKthLargest([-1, -5, -2, -3], 2) == -2


def test_kth_largest_all_equal_and_no_mutation():
    Solution = _load("kth_largest", "数组中的第K个最大元素.py").Solution
    nums = [5, 5, 5, 5, 5]
    assert Solution().findKthLargest(nums, 3) == 5
    assert nums == [5, 5, 5, 5, 5]


# -------------------------------------------------------------- 78. 搜索二维矩阵

def test_search_matrix_classic_found():
    Solution = _load("search_matrix", "搜索二维矩阵.py").Solution
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    assert Solution().searchMatrix(matrix, 3) is True


def test_search_matrix_classic_not_found():
    Solution = _load("search_matrix", "搜索二维矩阵.py").Solution
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    assert Solution().searchMatrix(matrix, 13) is False


def test_search_matrix_single_cell():
    Solution = _load("search_matrix", "搜索二维矩阵.py").Solution
    assert Solution().searchMatrix([[1]], 1) is True
    assert Solution().searchMatrix([[1]], 0) is False
    assert Solution().searchMatrix([[1]], 2) is False


def test_search_matrix_single_row_and_col():
    """验证非方阵（单行与单列）下 mid // n、mid % n 映射正确且不漏中点。"""
    Solution = _load("search_matrix", "搜索二维矩阵.py").Solution
    assert Solution().searchMatrix([[1, 3, 5]], 3) is True
    assert Solution().searchMatrix([[1, 3, 5]], 1) is True
    assert Solution().searchMatrix([[1, 3, 5]], 5) is True
    assert Solution().searchMatrix([[1, 3, 5]], 4) is False
    assert Solution().searchMatrix([[1], [3], [5]], 3) is True
    assert Solution().searchMatrix([[1], [3], [5]], 5) is True
    assert Solution().searchMatrix([[1], [3], [5]], 2) is False


def test_search_matrix_first_and_last_elements():
    Solution = _load("search_matrix", "搜索二维矩阵.py").Solution
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    assert Solution().searchMatrix(matrix, 1) is True
    assert Solution().searchMatrix(matrix, 60) is True


def test_search_matrix_out_of_range():
    Solution = _load("search_matrix", "搜索二维矩阵.py").Solution
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    assert Solution().searchMatrix(matrix, 0) is False
    assert Solution().searchMatrix(matrix, 100) is False


# ---------------------------------------------------------------- 79. 单词搜索

def test_word_search_classic_abcced():
    Solution = _load("word_search", "单词搜索.py").Solution
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert Solution().exist(board, "ABCCED") is True


def test_word_search_classic_see():
    Solution = _load("word_search", "单词搜索.py").Solution
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert Solution().exist(board, "SEE") is True


def test_word_search_cannot_reuse_cell():
    """同一单元格不能重复使用，'ABCB' 必须返回 False。"""
    Solution = _load("word_search", "单词搜索.py").Solution
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert Solution().exist(board, "ABCB") is False


def test_word_search_single_cell():
    Solution = _load("word_search", "单词搜索.py").Solution
    assert Solution().exist([["a"]], "a") is True
    assert Solution().exist([["a"]], "b") is False


def test_word_search_diagonal_not_allowed():
    Solution = _load("word_search", "单词搜索.py").Solution
    assert Solution().exist([["a", "b"], ["c", "d"]], "abcd") is False


def test_word_search_full_grid_path():
    Solution = _load("word_search", "单词搜索.py").Solution
    assert Solution().exist([["a", "b"], ["c", "d"]], "acdb") is True


def test_word_search_word_longer_than_board():
    Solution = _load("word_search", "单词搜索.py").Solution
    assert Solution().exist([["a", "a"]], "aaa") is False


# ---------------------------------------------------------------- 80. 螺旋矩阵

def test_spiral_matrix_3x3_square():
    Solution = _load("spiral_matrix", "螺旋矩阵.py").Solution
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert Solution().spiralOrder(matrix) == [1, 2, 3, 6, 9, 8, 7, 4, 5]


def test_spiral_matrix_3x4_rectangle():
    Solution = _load("spiral_matrix", "螺旋矩阵.py").Solution
    matrix = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
    ]
    assert Solution().spiralOrder(matrix) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]


def test_spiral_matrix_4x2_tall_rectangle():
    Solution = _load("spiral_matrix", "螺旋矩阵.py").Solution
    matrix = [
        [1, 2],
        [3, 4],
        [5, 6],
        [7, 8],
    ]
    assert Solution().spiralOrder(matrix) == [1, 2, 4, 6, 8, 7, 5, 3]


def test_spiral_matrix_single_cell():
    Solution = _load("spiral_matrix", "螺旋矩阵.py").Solution
    assert Solution().spiralOrder([[1]]) == [1]


def test_spiral_matrix_single_row_and_col():
    Solution = _load("spiral_matrix", "螺旋矩阵.py").Solution
    assert Solution().spiralOrder([[1, 2, 3, 4]]) == [1, 2, 3, 4]
    assert Solution().spiralOrder([[1], [2], [3], [4]]) == [1, 2, 3, 4]


def test_spiral_matrix_2x2_even_square():
    Solution = _load("spiral_matrix", "螺旋矩阵.py").Solution
    assert Solution().spiralOrder([[1, 2], [3, 4]]) == [1, 2, 4, 3]


def test_spiral_matrix_boundary_value_minus_100():
    """验证题目下界 -100 可被正常读取，不会与哨兵标记 -101 冲突。"""
    Solution = _load("spiral_matrix", "螺旋矩阵.py").Solution
    matrix = [[-100, 0], [100, -100]]
    assert Solution().spiralOrder(matrix) == [-100, 0, -100, 100]


# ------------------------------------------------------------ 81. 前 K 个高频元素

def test_top_k_frequent_classic():
    Solution = _load("top_k_frequent", "前 K 个高频元素.py").Solution
    assert sorted(Solution().topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]


def test_top_k_frequent_single():
    Solution = _load("top_k_frequent", "前 K 个高频元素.py").Solution
    assert Solution().topKFrequent([1], 1) == [1]


def test_top_k_frequent_negatives():
    Solution = _load("top_k_frequent", "前 K 个高频元素.py").Solution
    assert sorted(Solution().topKFrequent([-1, -1, 2, 2, 2, 3], 2)) == [-1, 2]


def test_top_k_frequent_k_equals_unique():
    Solution = _load("top_k_frequent", "前 K 个高频元素.py").Solution
    result = Solution().topKFrequent([4, 1, -1, 2, -1, 2, 3], 5)
    assert sorted(result) == [-1, 1, 2, 3, 4]


def test_top_k_frequent_all_same():
    Solution = _load("top_k_frequent", "前 K 个高频元素.py").Solution
    assert Solution().topKFrequent([7, 7, 7, 7], 1) == [7]


def test_top_k_frequent_unsorted():
    Solution = _load("top_k_frequent", "前 K 个高频元素.py").Solution
    result = Solution().topKFrequent([5, 3, 1, 1, 1, 3, 73, 1], 2)
    assert sorted(result) == [1, 3]


def test_top_k_frequent_top_one():
    Solution = _load("top_k_frequent", "前 K 个高频元素.py").Solution
    assert Solution().topKFrequent([10, 20, 30, 20, 10, 20], 1) == [20]


# ------------------------------------------------------------------ 运行入口

def _run_all():
    tests = [(name, fn) for name, fn in sorted(globals().items())
             if name.startswith("test_") and callable(fn)]
    passed, failed = 0, []

    for name, fn in tests:
        try:
            fn()
            passed += 1
            print("  PASS  {}".format(name))
        except AssertionError as exc:
            failed.append(name)
            print("  FAIL  {}  <- 断言失败 {}".format(name, exc))
        except Exception as exc:  # noqa: BLE001
            failed.append(name)
            print("  ERROR {}  <- {}: {}".format(name, type(exc).__name__, exc))

    print("\n{} passed, {} failed, {} total".format(passed, len(failed), len(tests)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(_run_all())
