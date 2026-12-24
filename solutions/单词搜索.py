class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])

        def search(row, col, cur_word):
            if cur_word == "":
                return True
            if row < 0 or row >= m:
                return False
            if col < 0 or col >= n:
                return False
            if board[row][col] != cur_word[0]:
                return False
            temp = board[row][col]
            board[row][col] = 0
            if (
                search(row - 1, col, cur_word[1:])
                or search(row, col + 1, cur_word[1:])
                or search(row + 1, col, cur_word[1:])
                or search(row, col - 1, cur_word[1:])
            ):
                return True
            board[row][col] = temp
            return False

        for row in range(0, m):
            for col in range(0, n):
                if search(row, col, word):
                    return True
        return False
