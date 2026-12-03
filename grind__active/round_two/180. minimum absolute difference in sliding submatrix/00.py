from typing import List


class Solution:
    def minAbsDiff(self, grid: List[List[int]], k: int) -> List[List[int]]:
        noOfRows, noOfCols = len(grid), len(grid[0])
        resGrid = []
        for ri, row in enumerate(grid):
            rowsLeft = noOfRows - ri
            if rowsLeft < k:
                break
            resRow = []
            for ci, val in enumerate(row):
                colsLeft = noOfCols - ci
                if colsLeft < k:
                    break

                resRow.append(self.absDiff(ri, ci, k, grid))
            resGrid.append(resRow)

        return resGrid

    def absDiff(self, sri, sci, dim, grid):
        numSet = set()
        for ri in range(sri, sri + dim):
            for ci in range(sci, sci + dim):
                numSet.add(
                    grid[ri][ci]
                )

        arr = list(numSet)
        if len(arr) == 1: return 0

        arr.sort()
        smallestGap = arr[1] - arr[0]

        for idx in range(2, len(arr)):
            curNum = arr[idx]
            prevNum = arr[idx - 1]

            if prevNum == curNum:
                continue


            curAbs = curNum - prevNum
            if curAbs < smallestGap:
                smallestGap = curAbs

        return smallestGap



arr = [
    [
        [
            [1,-2,3],
            [2, 3,5],
        ],
        2
    ],
    [
        [
            [3,5,1,2,3],
            [1,5,2,3,3],
            [2,5,5,1,3],
            [1,5,1,5,4],
            [1,2,3,4,1]
        ],
        3,
    ],
]
foo, bar = arr[-1]
sol = Solution()
res = sol.minAbsDiff(foo, bar)
print(res)