from collections import defaultdict

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = defaultdict(int)
        for i in s:
            d[i] += 1
            
        d = dict(sorted(d.items(), key=lambda item: item[1]))
        print(d)
        t = len(d)
        s = 0
        for c,v in d.items():
            if(t <= k):
                break
            s += v
            t -= 1
        return s