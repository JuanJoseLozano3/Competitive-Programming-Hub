class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        suma = [0]
        t = len(nums)
        for i in range(t):
            suma.append(suma[-1]+nums[i])
        res = float("inf")
        j = 0
        for i in range(1,t+1):
            izq = suma[i]//i
            if i==t:
                der = 0
            else:
                der = (suma[-1]-suma[i])//(t-i)
            r = abs(izq-der)
            if(r<res):
                res = r
                j = i-1
        return j