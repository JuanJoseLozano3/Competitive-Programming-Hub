class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        suma = 0
        for i in range(n):
            mi = nums[i]
            ma = nums[i]
            for j in range(i+1,n):
                if(nums[j]<mi):
                    mi= nums[j]
                if(nums[j]>ma):
                    ma= nums[j]
                suma += ma-mi
        return suma