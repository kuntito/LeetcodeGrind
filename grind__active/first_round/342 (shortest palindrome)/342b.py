class Solution:
    def shortestPalindrome(self, s: str) -> str:
        if self.isPal(s):
            return s

        streak = []
        longestIdx = None

        for idx, ch in enumerate(s):
            streak.append(ch)

            revStreak = ''.join(streak[::-1])

            if s[idx + 1:].startswith(revStreak) or s[idx + 2:].startswith(revStreak):
                longestIdx = idx
                
        if longestIdx is None:
            return s[::-1] + s[1:]


        streak = s[:longestIdx + 1]            
        revStreak = ''.join(streak[::-1])
        evenHalf = s[longestIdx + 1:]
        oddHalf = s[longestIdx + 2:]

        streakStr = ''.join(streak)
        if evenHalf.startswith(revStreak):
            return evenHalf[::-1] + evenHalf
        else:
            return oddHalf[::-1] + s[idx] + oddHalf

    def isPal(self, word):
        s, e = 0, len(word) - 1

        while s <= e:
            if word[s] != word[e]:
                return False
            s += 1
            e -= 1

        return True
    
arr = [
    "abcd",
    "aacecaaa",
]
foo = arr[-1]
sol = Solution()
res = sol.shortestPalindrome(foo)
print(res)