class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []

        def add_to_list(left, cur_List):
            for left in range(left, len(nums)):
                cur_List.append(nums[left])
                res.append(cur_List[:])
                add_to_list(left + 1, cur_List)
                cur_List.pop()

        add_to_list(0, [])
        res.append([])
        return res
