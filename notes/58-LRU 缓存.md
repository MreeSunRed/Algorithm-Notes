# LRU 缓存 (LRU Cache)

> LeetCode 146 · 难度：中等 · 标签：设计、哈希表、链表、双向链表

## 题目

请你设计并实现一个满足 **LRU（最近最少使用）缓存**约束的数据结构。

实现 `LRUCache` 类：

- `LRUCache(int capacity)` 以正整数作为容量 `capacity` 初始化 LRU 缓存
- `int get(int key)` 如果关键字 `key` 存在于缓存中，则返回关键字的值，否则返回 `-1`
- `void put(int key, int value)` 如果关键字 `key` 已经存在，则变更其数据值；如果不存在，则向缓存中插入该组 `key-value`。如果插入操作导致关键字数量超过 `capacity`，则应该**逐出最久未使用的关键字**

函数 `get` 和 `put` 必须以 **O(1)** 的平均时间复杂度运行。

```
输入:
["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
[[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]

输出:
[null, null, null, 1, null, -1, null, -1, 3, 4]
```

## 思路

### 需要同时满足两件事

| 需求 | 合适的数据结构 |
|------|----------------|
| 按 key 在 O(1) 内找到节点 | 哈希表 `key → node` |
| 在 O(1) 内调整「最近使用」顺序、删除最久未用节点 | **双向链表** |

单向链表无法在 O(1) 内把任意节点摘出来（拿不到前驱），所以必须用双向链表。

**核心设计**：

- 哈希表存 `key → 链表节点`，节点里同时保存 `key` 和 `value`
- 双向链表按使用顺序排列：**头部是最久未使用（LRU），尾部是最近使用（MRU）**
- `get` 命中时，把节点移动到尾部
- `put` 新节点时追加到尾部；超出容量时删除头部的真实节点

节点里为什么要存 `key`？淘汰链表头节点时，需要用它从哈希表里删除对应条目。

### 本仓库的实现

**结构**：

```python
head = Node()      # 哑节点（不存真实数据）
tail = head        # 初始时尾指针也指向哑节点
cache = {}         # key -> Node
```

用哑节点 `head` 的好处：链表永远不为空，删除第一个真实节点时不需要特判「前驱不存在」。

**`get(key)`**：

1. 不在哈希表 → 返回 `-1`
2. 就是尾节点 → 已经是最新，直接返回
3. 否则从原位置摘下来，接到尾节点后面，并更新 `tail`

摘除和拼接的顺序：

```python
nnext = node.next
node.pre.next = node.next      # 前驱跨过 node
nnext.pre = node.pre           # 后继接回前驱
node.pre = self.tail           # node 挂到尾部
node.next = None
self.tail.next = node
self.tail = node
```

**`put(key, value)`**：

- key 已存在：更新值，再调用 `get(key)` 把它移到尾部（刷新为最近使用）
- key 不存在：
  1. 新建节点，追加到尾部
  2. 若节点数 ≤ 容量，结束
  3. 否则淘汰 `head.next`（最久未使用），同时从哈希表删除它

**容量为 1 时**：插入新节点后 `head.next` 是旧节点，`tail` 是新节点，两者不同，走正常的淘汰分支，逻辑正确。

代码里的 `if old_node == self.tail` 分支对应「缓存中只有一个节点」的极端情况（容量为 0 时才会出现），LeetCode 保证容量 ≥ 1，所以实际上不会走到；保留它不影响正确性。

### 更短的写法：OrderedDict

Python 的 `collections.OrderedDict` 自带「按插入顺序」和 `move_to_end` / `popitem(last=False)`，可以直接实现：

```python
from collections import OrderedDict

class LRUCache(object):
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)     # 刷新为最近使用
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)   # 淘汰最久未使用
```

- 时间同样是 O(1) 平均
- 面试中可以先说「哈希表 + 双向链表」展示原理，再补充 `OrderedDict` 的工程写法

## 复杂度

- **时间 O(1) 平均**：哈希表查找 O(1)；链表的摘除、插入、删除都是 O(1)
- **空间 O(capacity)**：哈希表和链表各存 `capacity` 个节点

## 代码

```python
class LRUCache(object):
    class ulist:

        def __init__(self, key=0, value=0):
            self.pre = None
            self.next = None
            self.key = key
            self.value = value

    def __init__(self, capacity):
        """
        :type capacity: int
        """
        self.capacity = capacity
        self.cache = {}
        self.head = self.ulist()
        self.tail = self.head

    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        if self.tail is None:
            return -1
        if key in self.cache:
            node = self.cache[key]
            if node == self.tail:
                return node.value
            nnext = node.next
            node.pre.next = node.next
            nnext.pre = node.pre
            node.pre = self.tail
            node.next = None
            self.tail.next = node
            self.tail = node
            return self.cache[key].value
        return -1

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """

        if key in self.cache:
            self.cache[key].value = value
            self.get(key)
            return
        if key not in self.cache:
            new_node = self.ulist(value=value, key=key)
            self.cache[key] = new_node
            new_node.pre = self.tail
            self.tail.next = new_node
            self.tail = new_node
            if len(self.cache) <= self.capacity:
                return
            old_node = self.head.next
            if old_node == self.tail:
                self.tail = self.head
                self.head.next = None
                del self.cache[old_node.key]
                del old_node
                return
            old_node.next.pre = self.head
            self.head.next = old_node.next
            del self.cache[old_node.key]
            del old_node
            return
```

## 易错点

- **`get` 也要刷新顺序**：命中后必须把节点移到尾部，否则「最近使用」的信息会丢失，淘汰顺序就错了。
- **`put` 更新已有 key 也要刷新顺序**：不能只改 `value`；本实现通过调用 `get(key)` 完成移动。
- **淘汰时必须同时删哈希表**：只从链表摘除节点，`cache` 里还会留下指向已删除节点的引用，之后 `get` 会返回错误的旧值。必须 `del self.cache[old_node.key]`。
- **链表操作顺序**：先把节点从原位置摘下（前驱跨过它、后继接回前驱），再挂到尾部；顺序写反会断链或形成环。
- **`node.next` 为空的情况**：`get` 中移动节点前要确认它不是尾节点；本实现用 `if node == self.tail` 提前返回。
- **哑节点**：`head` 不存真实数据，`head.next` 才是 LRU 节点。如果忘了这一点，淘汰时会把哑节点删掉。
- **节点里必须存 key**：淘汰时需要靠它删除哈希表条目；只存 value 不够。
- **容量为 1**：插入后旧节点就是 `head.next`，`tail` 是新节点，正常淘汰；测试要覆盖。
- **`self.tail is None` 是死代码**：`tail` 始终指向哑节点或真实节点，不会为 `None`。删掉也不影响逻辑。
- **`del old_node` 不是链表操作**：它只是删除局部变量引用；节点已经从链表和哈希表中移除，Python 会自动回收。保留无害，但容易让人误以为它在断开链表。
- **命名**：嵌套类叫 `ulist` 语义不明，叫 `Node` 更清晰；`if key not in self.cache` 在上一个分支已经返回后必然为真，可以直接写 `else`。

## 边界测试

| 操作序列 | 预期 | 说明 |
|----------|------|------|
| `capacity=2`：`put(1,1), put(2,2), get(1), put(3,3), get(2), put(4,4), get(1), get(3), get(4)` | `1, -1, -1, 3, 4` | LeetCode 经典用例 |
| `capacity=1`：`put(1,1), put(2,2), get(1), get(2)` | `-1, 2` | 容量为 1，插入即淘汰 |
| `capacity=2`：`put(1,1), put(2,2), put(1,10), get(1), put(3,3), get(2)` | `10, -1` | 更新已有 key 并刷新顺序 |
| `capacity=2`：`put(1,1), put(2,2), get(1), put(3,3), get(1)` | `1` | `get` 刷新后，淘汰的是 2 而不是 1 |
| `capacity=2`：`get(99)` | `-1` | 查询不存在的 key |
| 连续 `put` 同一个 key | 不增加节点数 | 更新而不是新增 |

## 相关题目

- [460. LFU 缓存](https://leetcode.cn/problems/lfu-cache/) —— 按访问频率淘汰，需要「频率桶 + 双向链表」
- [432. 全 O(1) 的数据结构](https://leetcode.cn/problems/all-oone-data-structure/) —— 双向链表维护计数桶
- [380. O(1) 时间插入、删除和获取随机元素](https://leetcode.cn/problems/insert-delete-getrandom-o1/) —— 哈希表 + 数组的 O(1) 设计
- [381. O(1) 时间插入、删除和获取随机元素 - 允许重复](https://leetcode.cn/problems/insert-delete-getrandom-o1-duplicates-allowed/) —— 哈希表 + 动态数组
- [2353. 设计食物评分系统](https://leetcode.cn/problems/design-a-food-rating-system/) —— 哈希表 + 有序结构
