

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        arr = [0]*26
        for c in magazine:
            arr[ord(c) - ord('a')]+=1
        for c in ransomNote:
            i = ord(c) - ord('a')
            arr[i]-=1
            if (arr[i]<0):
                return False
        return True

A  = Solution()
print(A.canConstruct("ddasqda", "dasdsadsa"))