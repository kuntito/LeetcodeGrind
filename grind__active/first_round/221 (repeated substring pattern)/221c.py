class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        for idx in range(len(s)):
            sliceEnd = idx + 1
            slice = s[ :sliceEnd]
            if self.isRepeats(slice, s[sliceEnd:]):
                return True
            
        return False
    
    def isRepeats(self, substr, bigString):
        if not bigString:
            return False
        
        step = len(substr)
        for i in range(0, len(bigString), step):
            slice = bigString[i : i + step]
            if slice != substr:
                return False
            
        return True
    
arr = [
    "ababba",
]
foo = arr[-1]
sol = Solution()
res = sol.repeatedSubstringPattern(foo)
print(res)