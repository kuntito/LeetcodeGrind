import heapq

class Solution:
    def furthestBuilding(
        self,
        heights: list[int],
        bricks: int,
        ladders: int
    ) -> int:
        minHeap = []
        largestTotal = 0
        runningTotal = 0
        
        initLadders = ladders
        
        for idx, curH in enumerate(heights):
            nextH = heights[idx + 1] if idx + 1 < len(heights) else None
            if nextH and nextH > curH:
                diff = nextH - curH
                
                runningTotal += diff
                largestTotal += diff
                
                heapq.heappush(
                    minHeap,
                    diff
                )
                
                if len(minHeap) > initLadders:
                    smallest = heapq.heappop(
                        minHeap
                    )
                    largestTotal -= smallest
                    
                whatsLeft = runningTotal - largestTotal
                if bricks < whatsLeft:
                    return idx
                
        return len(heights) - 1
                    
        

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