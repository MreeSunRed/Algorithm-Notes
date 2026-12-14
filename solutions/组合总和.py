class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []

        def combi(cur_list, cur_sum, start_i):
            if cur_sum > target:
                return
            if cur_sum == target:
                res.append(cur_list[:])
            for i in range(start_i, len(candidates)):
                cur_list.append(candidates[i])
                cur_sum += candidates[i]
                combi(cur_list, cur_sum, i)
                cur_list.pop()
                cur_sum -= candidates[i]

        combi([], 0, 0)
        return res
