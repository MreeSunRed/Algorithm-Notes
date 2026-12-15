class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        last_hash = {}
        for i, ch in enumerate(s):
            if ch not in last_hash:
                last_hash[ch] = i
            else:
                last_hash[ch] = i
        i = 0
        res = []

        while i < len(s):
            cur_right = last_hash[s[i]]
            last_left = i
            while i <= cur_right:
                cur_right = max(last_hash[s[i]], cur_right)
                i += 1
            res.append((i - last_left))

        return res
