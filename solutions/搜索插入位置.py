class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        mid = int((left + right) / 2)
        while left <= right:
            if nums[mid] == target:
                return mid
            if nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
            mid = int((left + right) / 2)
        if left > mid:
            return left
        if right < 0:
            return 0
        return right
