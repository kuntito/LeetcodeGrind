class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        self.s = s
        self.p = p

        strIdx, pIdx = 0, 0
        return self.explore(strIdx, pIdx, {})

    def explore(self, strIdx, pIdx, memo):
        mitem = (strIdx, pIdx)
        if mitem in memo:
            return memo[mitem]

        if strIdx == len(self.s):
            if pIdx == len(self.p) or set(self.p[pIdx:]) == {'*'}:
                memo[mitem] = True
            else:
                memo[mitem] = False
            return memo[mitem]

        if pIdx == len(self.p):
            memo[mitem] = False
            return memo[mitem]

        chPattern = self.p[pIdx]
        chStr = self.s[strIdx]

        if chPattern.isalpha():
            if chPattern == chStr:
                return self.explore(
                    strIdx + 1,
                    pIdx + 1,
                    memo,
                )
        elif chPattern == '*':
            while pIdx + 1 < len(self.p) and self.p[pIdx + 1] == '*':
                pIdx += 1

            for si in range(len(self.s), strIdx - 1, -1):
                if self.explore(
                    si,
                    pIdx + 1,
                    memo,
                ):
                    memo[mitem] = True
                    return memo[mitem]
        elif chPattern == '?':
            return self.explore(
                strIdx + 1,
                pIdx + 1,
                memo,
            )

        memo[mitem] = False
        return memo[mitem]

arr = [
    [
        "aa",
        "*",
    ],
    [
        "",
        "******",
    ],
]
foo, bar = arr[-1]
sol = Solution()

res  = sol.isMatch(foo, bar)
print(res)