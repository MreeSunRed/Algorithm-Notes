class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res = []
        row, col = 0, 0
        m, n = len(matrix), len(matrix[0])
        num = m * n
        cur_num = 0
        while cur_num < num:
            while col < n and matrix[row][col] >= -100:
                res.append(matrix[row][col])
                matrix[row][col] = -101
                cur_num += 1
                col += 1
            col -= 1
            row += 1
            while row < m and matrix[row][col] >= -100:
                res.append(matrix[row][col])
                matrix[row][col] = -101
                cur_num += 1
                row += 1
            row -= 1
            col -= 1
            while col >= 0 and matrix[row][col] >= -100:
                res.append(matrix[row][col])
                matrix[row][col] = -101
                cur_num += 1
                col -= 1
            col += 1
            row -= 1
            while row >= 0 and matrix[row][col] >= -100:
                res.append(matrix[row][col])
                matrix[row][col] = -101
                cur_num += 1
                row -= 1
            row += 1
            col += 1
        return res
