class Solution:
    def canWinNim(self, n: int) -> bool:
        self.memo = {}

        stonesLeft = n
        myTurn = True

        return self.explore(
            myTurn,
            stonesLeft
        )

    def explore(self, myTurn, stonesLeft):
        mitem = (myTurn, stonesLeft)
        if mitem in self.memo:
            return self.memo[mitem]

        if stonesLeft <= 3:
            self.memo[mitem] = myTurn
            return myTurn

        a = self.explore(not myTurn, stonesLeft - 1)
        b = self.explore(not myTurn, stonesLeft - 2)
        c = self.explore(not myTurn, stonesLeft - 3)

        lst = (a, b, c)

        if myTurn:
            res = any(lst)
        else:
            res = all(lst)

        self.memo[mitem] = res
        return self.memo[mitem]