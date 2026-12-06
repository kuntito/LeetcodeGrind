from typing import List


class Solution:
    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        destinations = [(0, 0, health)]
        seen = set()
        
        rows, cols = len(grid), len(grid[0])
        finalDest = (rows - 1, cols - 1)
        
        while destinations:
            newDestinations = []
            
            for r, c, h in destinations:
                if grid[r][c]:
                    h -= 1
                if h <= 0: continue

                mitem = (r, c, h)
                if (mitem[0], mitem[1]) == finalDest: return True
                
                if mitem in seen: continue
                seen.add(mitem)
                
                for nei in self.getNeis(r, c, h, grid):
                    if nei in seen: continue
                    newDestinations.append(nei)
            
            destinations = newDestinations
        
        return False

    
    def getNeis(self, sri, sci, health, grid):
        candidates = [
            (sri - 1, sci),
            (sri + 1, sci),
            (sri, sci - 1),
            (sri, sci + 1),
        ]
        
        rows, cols = len(grid), len(grid[0])
        neis = []
        for r, c in candidates:
            if r < 0 or r == rows or c < 0 or c == cols:
                continue
            neis.append((
                r,
                c,
                health
            ))
            
        return neis

    
arr = [
    [        
        [
            [0,1,1,0,0,0],
            [1,0,1,0,0,0],
            [0,1,1,1,0,1],
            [0,0,1,0,1,0]
        ],
        3,
    ],
    [
        [
            [1,0,1,1],
            [0,0,0,1],
            [1,0,1,1],
            [0,1,1,0],
            [1,0,0,1]
        ],
        4
    ],
    [
        [
            [1,0,1,1],
            [1,0,1,1],
            [1,0,1,1],
            [1,1,1,1],
            [1,0,0,1]
        ],
        4
    ],
]
foo, bar = arr[-1]
sol = Solution()
res = sol.findSafeWalk(foo, bar)
print(res)