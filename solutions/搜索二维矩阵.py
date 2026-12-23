class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        left = 0
        right = m * n - 1

        while left <= right:
            mid = (left + right) // 2
            mid_num = matrix[mid // n][mid % n]
            if mid_num == target:
                return True
            if mid_num < target:
                left = mid + 1
            else:
                right = mid - 1
        return False
