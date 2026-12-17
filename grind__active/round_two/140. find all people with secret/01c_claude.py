class Solution:
    def findAllPeople(
        self,
        n: int,
        meetings: list[list[int]],
        firstPerson: int
    ) -> list[int]:
        knowsSecret = {0, firstPerson}

        meetingsHeap = [(tm, p1, p2) for p1, p2, tm in meetings]
        heapq.heapify(meetingsHeap)

        while meetingsHeap:
            meetingTime = meetingsHeap[0][0]

            uf = UnionFind()
            while meetingsHeap and meetingTime == meetingsHeap[0][0]:
                _, p1, p2 = heapq.heappop(meetingsHeap)
                uf.connect(p1, p2)

            # 3. After the time frame: judge every node by its true root.
            knownRoots = {uf.find(node) for node in uf.root if node in knowsSecret}
            for node in uf.root:
                if uf.find(node) in knownRoots:
                    knowsSecret.add(node)

        return list(knowsSecret)
    
class UnionFind():
    def __init__(self):
        self.root = {}
        self.rank = {}

    def initIfAtAll(self, node):
        if node not in self.root:
            self.root[node] = node
            self.rank[node] = 1

    # 1. The method: walk up to the true root, flattening as you go.
    def find(self, node):
        while node != self.root[node]:
            self.root[node] = self.root[self.root[node]]
            node = self.root[node]
        return node

    def connect(self, uno, dos):
        self.initIfAtAll(uno)
        self.initIfAtAll(dos)

        # 2. Inside connect: merge true roots, not parents.
        unoRoot = self.find(uno)
        dosRoot = self.find(dos)

        if unoRoot == dosRoot:
            return

        if self.rank[unoRoot] >= self.rank[dosRoot]:
            self.rank[unoRoot] += self.rank[dosRoot]
            self.root[dosRoot] = unoRoot
        else:
            self.rank[dosRoot] += self.rank[unoRoot]
            self.root[unoRoot] = dosRoot
        