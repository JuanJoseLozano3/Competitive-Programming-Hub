from collections import defaultdict

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        b = defaultdict(int)
        f = defaultdict(int)
        t = len(nums)
        for i in range(t):
            b[nums[i]] = i
            f[i] = nums[i]

        for i in operations:
            p = b[i[0]]
            b[i[1]] = p
            f[p] = i[1]

        
        fi = []
        for cl, va in f.items():
            fi.append(va)
        return fi