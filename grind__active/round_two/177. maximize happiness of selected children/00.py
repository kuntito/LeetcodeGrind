import heapq
from typing import List

class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        decr = 0
        maxHeap = [-h for h in happiness]
        heapq.heapify(maxHeap)

        maxHappiness = 0
        while decr < k:
            h = -1 * heapq.heappop(maxHeap)
            h = max(
                0,
                h - decr
            )

            if h == 0:
                break

            maxHappiness += h
            decr += 1

        return maxHappiness