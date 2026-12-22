class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        row0 = False
        col0 = False
        for row in range(0, len(matrix)):
            for col in range(0, len(matrix[row])):
                if row == 0:
                    if matrix[0][col] == 0:
                        row0 = True
                if col == 0:
                    if matrix[row][0] == 0:
                        col0 = True
                if matrix[row][col] == 0:
                    matrix[0][col] = 0
                    matrix[row][0] = 0
        for row in range(1, len(matrix)):
            for col in range(1, len(matrix[row])):
                if matrix[0][col] == 0 or matrix[row][0] == 0:
                    matrix[row][col] = 0
        if row0:
            for col in range(0, len(matrix[0])):
                matrix[0][col] = 0
        if col0:
            for row in range(0, len(matrix)):
                matrix[row][0] = 0
