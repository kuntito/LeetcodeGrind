class Solution:
    def isNumber(self, s: str) -> bool:
        numberStr = None
        exponentStr = None
        
        if s[0] in '-+':
            s = s[1:]
            
        dim = len(s)
        for idx in range(dim-1, -1, -1):
            ch = s[idx]
            if ch.lower() == 'e':
                exponentStr = s[idx:]
                numberStr = s[:idx]
                break
                
        if exponentStr is None:
            numberStr = s
            
        return self.isValidNum(numberStr)\
            and self.isValidExponent(exponentStr)
            
    def isValidNum(self, numStr):
        if not numStr:
            return False

        decimalCount = 0
        digitCount = 0
        for ch in numStr:
            if ch == '.':
                decimalCount += 1
                if decimalCount > 1:
                    return False
            elif ch.isdigit():
                digitCount += 1
            else:
                return False

        return digitCount > 0
    
    def isValidExponent(self, exponentStr):
        if exponentStr is None:
            return True
        if len(exponentStr) == 1:
            return False
        
        # skip the 'e', start at index 1
        if exponentStr[1] in "-+":
            digits = exponentStr[2:]
        else:
            digits = exponentStr[1:]
            
            
        for ch in digits:
            if not ch.isdigit():
                return False
            
        return len(digits) > 0
    
arr = [
    "0",
    ".",
    "e",
    ".1",
    "0e",
]
foo = arr[-1]
sol = Solution()
res = sol.isNumber(foo)
print(res)