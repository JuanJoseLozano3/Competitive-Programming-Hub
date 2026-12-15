class Solution:
    def replaceDigits(self, s: str) -> str:
        dic = {}
        dic2 = {}
        for i in range(26):
            dic[chr(ord('a') + i)] = i
            dic2[i] = chr(ord('a') + i)

        f = ""
        for i in range(len(s)):
            if s[i] in dic:
                f+=s[i]
            else:
                c = dic[s[i-1]] + int(s[i])
                print(c)
                f+=dic2[c]
        return f