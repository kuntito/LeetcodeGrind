class Solution:
    def furthestBuilding(
        self,
        heights: list[int],
        bricks: int,
        ladders: int
    ) -> int:
        
        startIdx = 0
        return self.explore(startIdx, heights, bricks, ladders)
    
    def explore(
        self,
        startIdx,
        heights,
        bricks,
        ladders
    ):
        dim = len(heights)
        if startIdx == dim:
            return dim - 1
        
        idx = startIdx

        cur = heights[idx]
        nextH = heights[idx + 1] if idx + 1 < dim else None

        resOne, resTwo = 0, 0

        if nextH and nextH > cur:
            diff = nextH - cur
            if bricks >= diff:
                resOne = self.explore(
                    idx + 1,
                    heights,
                    bricks - diff,
                    ladders
                )
                
            if ladders > 0:
                resTwo = self.explore(
                    idx + 1,
                    heights,
                    bricks,
                    ladders - 1
                )
        else:
            return self.explore(
                idx + 1,
                heights,
                bricks,
                ladders,
            )
                
        return max(resOne, resTwo, startIdx)

arr = [
    [
        [4,12,2,7,3,18,20,3,19],
        10,
        2,
    ],
    [
        [1,5,1,2,3,4,10000],
        4,
        1,
    ],
]
foo, bar, baz = arr[-1]
sol = Solution()
res = sol.furthestBuilding(foo, bar, baz)
print(res)