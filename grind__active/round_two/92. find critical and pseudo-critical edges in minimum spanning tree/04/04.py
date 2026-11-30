import heapq

class Solution:
    def findCriticalAndPseudoCriticalEdges(
        self,
        n: int, 
        edges: list[list[int]]
    ) -> list[list[int]]:
        
        self.edgeMap = {}
        self.totalMsts = 0
    
        for node in range(n):
            self.explore(node)
            
        critical, pseudocritical = [], []
        for edge, count in self.edgeMap.items():
            if count == self.totalMsts:
                critical.append(edge)
            else:
                pseudocritical.append(edge)
                
        return critical, pseudocritical
    
    def explore(
        self,
        node,
        seenNodes,
        minHeap,
        totalNodeCount
    ):
        if not minHeap:
            pass
        
        
            