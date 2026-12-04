from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        def lcm(x, y):
            return (x * y) // gcd(x, y)

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        low = 1
        high = n * min(a, b, c)

        while low < high:
            mid = (low + high) // 2

            count = (
                mid // a + mid // b + mid // c
                - mid // ab - mid // ac - mid // bc
                + mid // abc
            )

            if count < n:
                low = mid + 1
            else:
                high = mid

        return low
        