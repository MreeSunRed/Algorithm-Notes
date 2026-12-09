class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums) == 1:
            return 0
        reach = 0
        jump_num = 0
        max_reach = 0

        for i, v in enumerate(nums):
            cur_reach = i + v
            reach = max(cur_reach, reach)
            if i == max_reach:
                jump_num += 1
                max_reach = reach
                if max_reach >= len(nums) - 1:
                    break
        return jump_num
