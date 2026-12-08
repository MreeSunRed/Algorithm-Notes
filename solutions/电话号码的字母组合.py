class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        let_hash = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"],
        }
        res = []
        cur_word = ""
        digits_list = list(digits)

        def wordCom(dlist):
            nonlocal cur_word
            if len(dlist) == 1:
                for let in let_hash[dlist[0]]:
                    cur_word += let
                    res.append(cur_word[:])
                    cur_word = cur_word[:-1]
                return
            for let in let_hash[dlist[0]]:
                cur_word += let
                wordCom(dlist[1:])
                cur_word = cur_word[:-1]

        wordCom(digits_list)
        return res
