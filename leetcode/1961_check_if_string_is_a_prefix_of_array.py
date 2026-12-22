class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        p = ""
        v = 0
        for i in range(len(s)):
            if(len(p)<i+1):
                if(v == len(words)):
                    return False
                p+=words[v]
                v+=1
            if(p[i]!=s[i]):
                return False
        return len(p)==len(s)
        
        
        