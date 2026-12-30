class Solution:
    def numberOfStableArrays(self, zero: int, one: int, limit: int) -> int:
        depth = 0
        lastZeroDepth = None
        lastOneDepth = None

        self.limit = limit + 1

        return self.explore(
            zero,
            one,
            depth,
            lastZeroDepth,
            lastOneDepth,
        )

    def explore(
        self,
        zerosLeft,
        onesLeft,
        curDepth,
        lastZeroDepth,
        lastOneDepth,
    ):
        curDepth += 1
        startWin = curDepth - self.limit

        window = range(
            startWin,
            curDepth + 1
        )
        
        if lastOneDepth is None or lastZeroDepth is None:
            isWithinLimits = True
        else:
            isWithinLimits = lastZeroDepth in window and lastOneDepth in window
        if not isWithinLimits:
            return 0
        if zerosLeft + onesLeft == 0:
            return 1


        count = 0
        if zerosLeft:
            count += self.explore(
                zerosLeft - 1,
                onesLeft,
                curDepth,
                curDepth,
                lastOneDepth
            )
        
        if onesLeft:
            count += self.explore(
                zerosLeft,
                onesLeft - 1,
                curDepth,
                lastZeroDepth,
                curDepth
            )

        return count


arr = [
    [
        1,
        1,
        2,
    ],
    [
        1,
        2,
        1,
    ]
]
foo, bar, baz = arr[-1]
sol = Solution()

res = sol.numberOfStableArrays(foo, bar, baz)
print(res)