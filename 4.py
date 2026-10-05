class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
            if i in "({[":
               stack.append(i)
            else:
                if not stack  :
                    return False
                elif i == "}" and stack[-1] == "{":
                    del stack[-1]
                elif i == ")" and stack[-1] == "(":
                    del stack[-1]
                elif i == "]" and stack[-1] == "[":
                    del stack[-1]
                else:
                    return False

        return not stack
        
A  = Solution()
A.isValid("{(){")