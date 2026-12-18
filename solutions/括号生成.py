class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []

        def blanket(c_num, rc_num, cur_blanket):
            if c_num == rc_num and c_num == n:
                res.append(cur_blanket[:])
                return
            if c_num > rc_num:
                cur_blanket += ")"
                blanket(c_num, rc_num + 1, cur_blanket)
                cur_blanket = cur_blanket[:-1]
            if c_num < n:
                cur_blanket += "("
                blanket(c_num + 1, rc_num, cur_blanket)
                cur_blanket = cur_blanket[:-1]

        blanket(0, 0, "")
        return res
