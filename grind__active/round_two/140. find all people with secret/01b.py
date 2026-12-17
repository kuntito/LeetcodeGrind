import heapq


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
                root = uf.root[p1]
                
                if p1 in knowsSecret or p2 in knowsSecret:
                    knowsSecret.add(root)
                    
            for node, root in uf.root.items():
                if root in knowsSecret:
                    knowsSecret.add(node)
                elif node in knowsSecret:
                    knowsSecret.add(root)

        return list(knowsSecret)
    
class UnionFind():
    def __init__(self):
        self.root = {}
        self.rank = {}

    def initIfAtAll(self, node):
        if node not in self.root:
            self.root[node] = node
            self.rank[node] = 1
            
    def connect(self, uno, dos):
        self.initIfAtAll(uno)
        self.initIfAtAll(dos)

        unoRoot = self.root[uno]
        dosRoot = self.root[dos]
        
        if unoRoot == dosRoot:
            return
            
        if self.rank[unoRoot] >= self.rank[dosRoot]:
            self.rank[unoRoot] += self.rank[dosRoot]
            self.root[dosRoot] = unoRoot
        else:
            self.rank[dosRoot] += self.rank[unoRoot]
            self.root[unoRoot] = dosRoot
        
# TODO, it passes on leetcode but it shouldn't
# reason is, what i call root in the implementation
# is really the direct parent of each node.
# i should use a function to walk up to the root.

# the following test case should return [0, 2, 3, 4, 5]
# this code returns [0, 2, 3, 5]
    # [
    #     7,
    #     [
    #         [2, 4, 1],
    #         [3, 5, 1],
    #         [4, 5, 1],
    #     ],
    #     3,
    # ]

arr = [
    [
        5,
        [[1,3,3],[2,0,3],[2,3,3]],
        4,
    ],
    [
        9,
        [
            [6,1,3],
            [7,0,3],
            [6,7,3],
            [7,3,4],
            [8,2,4],
            [5,4,7],
            [2,5,7],
            [1,4,7],
            [0,5,8],
            [0,4,9],
        ],
        1,
    ],
    [
        7,
        [
            [2, 4, 1],
            [3, 5, 1],
            [4, 5, 1],
        ],
        3,
    ]
]
foo, bar, baz = arr[-1]
sol = Solution()
res = sol.findAllPeople(foo, bar, baz)
print(res)