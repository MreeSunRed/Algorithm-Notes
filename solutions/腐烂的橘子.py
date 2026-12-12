from collections import deque


class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        dq = deque()
        orange_num = 0
        cor_orange = 0
        for row in range(0, len(grid)):
            for col in range(0, len(grid[row])):
                if grid[row][col] != 0:
                    orange_num += 1
                if grid[row][col] == 2:
                    cor_orange += 1
                    dq.append((row, col))
        minute = 0
        while cor_orange != orange_num and dq:
            minute += 1
            cur_dq = dq.copy()
            dq = deque()
            while cur_dq:
                cur_row, cur_col = cur_dq.popleft()
                if cur_col - 1 >= 0 and grid[cur_row][cur_col - 1] == 1:
                    cor_orange += 1
                    grid[cur_row][cur_col - 1] = 2
                    dq.append((cur_row, cur_col - 1))
                if cur_row - 1 >= 0 and grid[cur_row - 1][cur_col] == 1:
                    cor_orange += 1
                    grid[cur_row - 1][cur_col] = 2
                    dq.append((cur_row - 1, cur_col))
                if cur_col + 1 < len(grid[0]) and grid[cur_row][cur_col + 1] == 1:
                    cor_orange += 1
                    grid[cur_row][cur_col + 1] = 2
                    dq.append((cur_row, cur_col + 1))
                if cur_row + 1 < len(grid) and grid[cur_row + 1][cur_col] == 1:
                    cor_orange += 1
                    grid[cur_row + 1][cur_col] = 2
                    dq.append((cur_row + 1, cur_col))
        if orange_num != cor_orange:
            return -1
        return minute
