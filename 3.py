class Solution:
    ROMAN = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    BIGRAMS = {'IV':4,'IX':9,'XL':40,'XC':90,'CD':400,'CM':900}

    def romanToInt(self, s: str) -> int:
        chislo = 0
        i = 0
        n = len(s)
        while i < n:
            pair = s[i:i+2]
            if i + 1 < n and pair in self.BIGRAMS:
                chislo += self.BIGRAMS[pair]
                i += 2
            else:
                chislo += self.ROMAN[s[i]]
                i += 1
        return chislo