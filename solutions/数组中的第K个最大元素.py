import heapq
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        res = []
        for num in nums:
            heapq.heappush(res, -1 * num)
        for _ in range(0, k - 1):
            heapq.heappop(res)
        return heapq.heappop(res) * -1
