class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        l = []
        for i in nums:
            l.append(abs(i))
        l = sorted(l)
        return l[-1]*l[-2]*10**5
                