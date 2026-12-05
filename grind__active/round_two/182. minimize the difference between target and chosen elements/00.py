class Solution:
    def minimizeTheDifference(self, mat: list[list[int]], target: int) -> int:
        self.smallestDiff = None
        self.grid = mat
        self.target = target

        rowIdx = 0
        runningSum = 0
                
        self.explore(rowIdx, runningSum)
        
        return self.smallestDiff
    
    def explore(self, rowIdx, runningSum):
        if rowIdx == len(self.grid):
            absDiff = abs(self.target - runningSum)
            if self.smallestDiff is None:
                self.smallestDiff = absDiff
            elif absDiff < self.smallestDiff:
                self.smallestDiff = absDiff
            return
        if runningSum > self.target:
            return
        
        for num in self.grid[rowIdx]:
            self.explore(rowIdx + 1, runningSum + num)

arr = [
    [
        [
            [1,2,3],
            [4,5,6],
            [7,8,9]
        ],
        13
    ],
    [
        [[1],[2],[3]], 100
    ],
    [
        [[1,2,9,8,7]], 6
    ],
    [
        [[10,3,7,7,9,6,9,8,9,5],[1,1,6,8,6,7,7,9,3,9],[3,4,4,1,3,6,3,3,9,9],[6,9,9,3,8,7,9,6,10,6]],
        5
    ]
]
foo, bar = arr[-1]

sol = Solution()
res = sol.minimizeTheDifference(foo, bar)
print(res)