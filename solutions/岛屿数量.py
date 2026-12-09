class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        grid_hash = {}
        cols = len(grid[0])
        max_num = 0
        grid = [[0] + row + [0] for row in grid]
        grid = [[0] * (cols + 2)] + grid + [[0] * (cols + 2)]

        def dfs(row, col, cur_num):
            if grid[row][col] == "1" and (row, col) not in grid_hash:
                grid_hash[(row, col)] = cur_num
                if grid[row - 1][col] == "1":
                    dfs(row - 1, col, cur_num)
                if grid[row + 1][col] == "1":
                    dfs(row + 1, col, cur_num)
                if grid[row][col - 1] == "1":
                    dfs(row, col - 1, cur_num)
                if grid[row][col + 1] == "1":
                    dfs(row, col + 1, cur_num)
            else:
                return

        for row_i, row in enumerate(grid):
            for i, is_grid in enumerate(row):
                if is_grid == "1" and (row_i, i) not in grid_hash:
                    max_num += 1
                    dfs(row_i, i, max_num)
        return max_num
