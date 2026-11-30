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
