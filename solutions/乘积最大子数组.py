class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        mul_max = nums[0]
        num_max = mul_max
        num_min = mul_max
        for i in nums[1:]:
            if i < 0:
                num_max, num_min = num_min, num_max
            num_max = max(num_max * i, i)
            num_min = min(num_min * i, i)
            mul_max = max(mul_max, num_max)
        return mul_max
