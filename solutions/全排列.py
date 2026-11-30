class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        cur_set = set()

        def search(cur):
            if len(cur) == len(nums):
                res.append(cur[:])
                return
            for val in nums:
                if val not in cur_set:
                    cur.append(val)
                    cur_set.add(val)
                    search(cur)
                    cur.pop()
                    cur_set.discard(val)

        search([])
        return res
