from typing import List


class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        edges = self.getEdges(isConnected)

        self.nodeToParent = {}
        for one, two in edges:
            self.nodeToParent[one] = one
            self.nodeToParent[two] = two
        

        for e in edges:
            self.join(e)

        return sum(1 for node in self.nodeToParent if node == self.nodeToParent[node])

    def findRoot(self, node):
        while node != self.nodeToParent[node]:
            node = self.nodeToParent[node]

        return node
        

    def join(self, edge):
        nodeOne, nodeTwo = edge

        rootOne = self.findRoot(nodeOne)
        rootTwo = self.findRoot(nodeTwo)

        if rootOne != rootTwo:
            self.nodeToParent[rootOne] = rootTwo


    def getEdges(self, grid):
        edges = []
        for idxOne, row in enumerate(grid):
            for idxTwo, isConn in enumerate(row):
                if isConn:
                    edges.append((idxOne, idxTwo))

        return edges