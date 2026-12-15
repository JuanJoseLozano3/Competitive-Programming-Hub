from collections import defaultdict
class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        a = defaultdict(int)
        for i in bills:
            a[i] += 1
            if(i == 5):
                continue
            elif(i == 10):
                if(a[5]<1):
                    return False
                else:
                    a[5]-=1
            elif(i == 20):
                if(a[10]>0 and a[5]<1):
                    return False
                elif(a[10]<1 and a[5]<3):
                    return False
                else:
                    if(a[10]>0):
                        a[10] -= 1
                        a[5] -= 1
                    else:
                        a[5] -= 3
        return True