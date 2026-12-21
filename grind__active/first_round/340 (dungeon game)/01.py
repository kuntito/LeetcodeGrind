import heapq

class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        minHeap = [
            [
                0,
                -1 * dungeon[0][0],
                (0, 0),
            ],
        ]

        rows, cols = len(dungeon), len(dungeon[0])
        self.rows = rows
        self.cols = cols 

        finalDest = (rows - 1, cols - 1)
        seen = set()

        while minHeap:
            lowestNegative, runningCost, pos = heapq.heappop(minHeap)
            runningCost = -1 * runningCost
            lowestNegative = -1 * lowestNegative
            
            print(dungeon[pos[0]][pos[1]])
            
            if pos in seen: continue
            seen.add(pos)

            if runningCost < lowestNegative:
                lowestNegative = runningCost

            if pos == finalDest:
                return abs(lowestNegative) + 1

            for nei in self.getNei(pos):
                if nei in seen: continue

                neiRi, neiCi = nei
                heapq.heappush(
                    minHeap,
                    (
                        -1 * lowestNegative,
                        -1 * (runningCost + dungeon[neiRi][neiCi]),
                        nei,
                    )
                )

    def getNei(self, pos):
        r, c = pos
        candidates = [
            (r + 1, c),
            (r, c + 1),
        ]

        return [(r, c) for r, c in candidates if r >= 0 and r < self.rows and c >= 0 and c < self.cols]

arr = [
    [
        [-2,-3,3],
        [-5,-10,1],
        [10,30,-5]
    ],
    [[0]],
    [# tricky test case
        [1,-3,3],
        [0,-2,0],
        [-3,-3,-3],
    ]
]
foo = arr[-1]
sol = Solution()
res = sol.calculateMinimumHP(foo)

print(res)