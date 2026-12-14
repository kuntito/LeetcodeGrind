class Solution:
    def shortestPalindrome(self, s: str) -> str:
        leftPt, rightPt = -1, len(s)
        
        while leftPt < rightPt:
            rightPt -= 1
            if s[leftPt + 1] == s[rightPt]:
                leftPt += 1
                
        rightHalf = s[rightPt + 1:]
        if leftPt == rightPt:            
            return rightHalf[::-1] + s[rightPt] + rightHalf
        
        return rightHalf[::-1] + rightHalf

arr = [
    "aa",
    "aacecaaa",
    "abcd",
    "aabba"
]
foo = arr[-1]
sol = Solution()
res = sol.shortestPalindrome(foo)
print(res)