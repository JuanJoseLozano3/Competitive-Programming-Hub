
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        
        t1 = len(s)
        t2 = len(sub)
        m = set()
        for i in mappings:
            for j in range(t2):
                if(sub[j]==i[0]):
                    m.add((j, i[1]))        
        
        for i in range(t2-1,t1):
            f = True
            for j in range(t2-1,-1,-1):
                if(s[i-j] == sub[t2-1-j]):
                    continue
                if((t2-j-1, s[i-j]) not in m):
                    f = False
                    break
            if f:
                return True
                
        return False

                

            