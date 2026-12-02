class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
    def __repr__(self):
        return f'({self.val})'

class Solution:
    def isEvenOddTree(self, root: TreeNode | None) -> bool:
        level = [root]
        levelCount = 0

        while level:
            isEvenLevel = levelCount % 2 == 0
        

            newLevel = []
            prev = None
            for node in level:
                if node.left:
                    newLevel.append(node.left)
                if node.right:
                    newLevel.append(node.right)

                isNumEven = node.val % 2 == 0
                if isEvenLevel:
                    if isNumEven:
                        return False
                    if prev is not None and prev >= node.val:
                        return False
                else:
                    if not isNumEven:
                        return False
                    if prev is not None and node.val >= prev:
                        return False

                prev = node.val

            level = newLevel
            levelCount += 1

        return True


foo = TreeNode(
    13,
    left=TreeNode(
        34,
        left=TreeNode(
            23,
            left=TreeNode(
                44,
                left=TreeNode(
                    3,
                    left=TreeNode(30),
                    right=None,
                ),
                right=TreeNode(
                    7,
                    left=TreeNode(
                        26,
                        left=TreeNode(15),
                        right=TreeNode(
                            19,
                            left=TreeNode(48),
                            right=None,
                        ),
                    ),
                    right=None,
                ),
            ),
            right=TreeNode(
                40,
                left=TreeNode(9),
                right=TreeNode(
                    11,
                    left=TreeNode(24),
                    right=None,
                ),
            ),
        ),
        right=TreeNode(
            25,
            left=TreeNode(
                36,
                left=TreeNode(
                    15,
                    left=TreeNode(20),
                    right=TreeNode(
                        16,
                        left=TreeNode(23),
                        right=None,
                    ),
                ),
                right=TreeNode(
                    17,
                    left=TreeNode(
                        12,
                        left=TreeNode(
                            27,
                            left=TreeNode(46),
                            right=None,
                        ),
                        right=TreeNode(29),
                    ),
                    right=TreeNode(
                        10,
                        left=TreeNode(
                            33,
                            left=TreeNode(
                                42,
                                left=TreeNode(19),
                                right=None,
                            ),
                            right=TreeNode(38),
                        ),
                        right=TreeNode(
                            37,
                            left=TreeNode(34),
                            right=TreeNode(32),
                        ),
                    ),
                ),
            ),
            right=TreeNode(
                34,
                left=TreeNode(21),
                right=TreeNode(
                    25,
                    left=TreeNode(8),
                    right=None,
                ),
            ),
        ),
    ),
    right=TreeNode(
        32,
        left=TreeNode(
            27,
            left=TreeNode(30),
            right=TreeNode(
                30,
                left=TreeNode(27),
                right=TreeNode(31),
            ),
        ),
        right=TreeNode(
            29,
            left=TreeNode(
                28,
                left=TreeNode(
                    35,
                    left=TreeNode(6),
                    right=None,
                ),
                right=None,
            ),
            right=TreeNode(
                26,
                left=TreeNode(37),
                right=None,
            ),
        ),
    ),
)
sol = Solution()
res = sol.isEvenOddTree(foo)
print(res)