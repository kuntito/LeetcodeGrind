from collections import defaultdict
from typing import List
import heapq


class Solution:
    def findCriticalAndPseudoCriticalEdges(
        self,
        n: int,
        edges: List[List[int]]
    ) -> List[List[int]]:
        if len(edges) == 1:
            return [[0], []]
        
        self.nodeCount = n
        self.nodeToNeighbors = self.getNodeToNeighbors(edges)
        
        mstWeight = self.findMstWeight(edges)
        
        critical, pseudocritical = [], []
        for idx, e in enumerate(edges):
            spanningWeightWithout = self.findMstWeight(
                edges=edges,
                omitIdx=idx
            )
            if spanningWeightWithout != mstWeight:
                critical.append(idx)
            elif spanningWeightWithout == mstWeight:
                spanningWeightWith = self.findMstWeight(
                    edges=edges,
                    includeIdx=idx
                )
                if spanningWeightWith == mstWeight:
                    pseudocritical.append(idx)
                
        return [critical, pseudocritical]
    
    def getNodeToNeighbors(self, edges):
        nodeToNei = defaultdict(list)
        
        for idx, e in enumerate(edges):
            nodeOne, nodeTwo, weight = e
            nodeToNei[nodeOne].append((nodeTwo, weight, idx))
            nodeToNei[nodeTwo].append((nodeOne, weight, idx))
        
        return nodeToNei
    
    
    def findMstWeight(self, edges, omitIdx=None, includeIdx=None):
        if len(edges) == 0:
            return 0
        
        # how exactly do you find the mst?
        # well, you pick any edge as the first.
        # place in a heap, with it's weight leading the conversation.
        
        # pop it, place it's neighbors in the heap.
        # mark the node as seen.
        # track the weight
        # and when seen all edges
        # you stop iterating and return.
        
        weight = 0
        seen = set()
        minHeap = []
        
                
        if omitIdx is None and includeIdx is None:
           edgeWeight = 0
           edgeIdx = -1 
           nodeVal = edges[0][0]
        elif omitIdx is not None:
            for idx, e in enumerate(edges):
                if idx != omitIdx:
                    edgeWeight = 0
                    edgeIdx = -1
                    nodeVal = e[0]
                    break
        elif includeIdx is not None:
            includedEdge = edges[includeIdx]
            nOne, nTwo, edgWei = includedEdge
            seen.add(nOne)
            weight += edgWei
                        
            for nei in self.nodeToNeighbors[nOne]:
                neiNodeVal, neiWeight, neiEdgeIdx = nei
                
                heapq.heappush(
                    minHeap, 
                    (
                        neiWeight,
                        neiEdgeIdx, 
                        neiNodeVal
                    )
                )
            
            edgeWeight = 0
            edgeIdx = -1
            nodeVal = nTwo
        
        heapq.heappush(
            minHeap,
            (edgeWeight, edgeIdx, nodeVal)
        )
        
        while len(seen) < self.nodeCount and minHeap:
            edgeWeight, edgeIdx, nodeVal = heapq.heappop(minHeap)
            if edgeIdx == omitIdx:
                continue
            
            if nodeVal in seen: continue
            seen.add(nodeVal)
            weight += edgeWeight
            
            for nei in self.nodeToNeighbors[nodeVal]:
                neiNodeVal, neiWeight, neiEdgeIdx = nei
                if neiNodeVal in seen:
                    continue
                
                heapq.heappush(
                    minHeap, 
                    (
                        neiWeight,
                        neiEdgeIdx, 
                        neiNodeVal
                    )
                )
                
        return weight

arr = [
    [
        5, 
        [
            [0,1,1],
            [1,2,1],
            [2,3,2],
            [0,3,2],
            [0,4,3],
            [3,4,3],
            [1,4,6]
        ]
    ],
    [
        6,
        [
            [0,1,1],
            [1,2,1],
            [0,2,1],
            [2,3,4],
            [3,4,2],
            [3,5,2],
            [4,5,2]
        ],
    ],
    [
        2,
        [[0,1,3]]
    ]
]
foo, bar = arr[-1]
sol = Solution()
res = sol.findCriticalAndPseudoCriticalEdges(foo, bar)
print(res)