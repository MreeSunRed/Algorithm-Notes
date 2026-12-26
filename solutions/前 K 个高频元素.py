from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        nums_hash = dict(Counter(nums))
        res = []
        for key, val in sorted(nums_hash.items(), key=lambda x: x[1], reverse=True):
            if k > 0:
                res.append(key)
                k -= 1
            else:
                break
        return res
