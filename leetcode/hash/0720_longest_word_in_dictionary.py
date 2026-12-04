class Solution:
    def longestWord(self, words: list[str]) -> str:
        w = sorted(words)
        #print(w)
        hay = set(w)
        f = []
        t = 0
        for i in range(len(w)-1,-1,-1):
            pal = w[i]
            k = len(pal)
            #if(k<t):
            #    break
            enc = True
            p = ""
            for j in range(k-1):
                p += pal[j]
                if(p not in hay):
                    enc = False
                    break
            if(enc):
                f.append(pal)
                t = k
        
        if(len(f)==0):
            return ""
        f = sorted(f, key=len)
        return f[-1]
