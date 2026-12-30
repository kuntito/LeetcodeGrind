class Solution:
    def numTeams(self, rating: list[int]) -> int:
        self.rating = rating

        arr = []
        incrCount = self.exploreIncr(
            0,
            float("-inf"),
            arr,
        )

        decrCount = self.exploreDecr(
            0,
            float("inf"),
            arr,
        )

        return incrCount + decrCount


    def exploreIncr(
        self,
        startIdx,
        prevNum,
        arr,
    ):
        if len(arr) ==  3:
            return 1
        if startIdx == len(self.rating):
            return 0


        count = 0
        for idx in range(startIdx, len(self.rating)):
            num = self.rating[idx]
            if num > prevNum:
                arr.append(num)
                count += self.exploreIncr(
                    idx + 1,
                    num,
                    arr
                )
                arr.pop()

        return count


    def exploreDecr(
        self,
        startIdx,
        prevNum,
        arr,
    ):
        if len(arr) ==  3:
            return 1
        if startIdx == len(self.rating):
            return 0

        count = 0
        for idx in range(startIdx, len(self.rating)):
            num = self.rating[idx]
            if num < prevNum:
                arr.append(num)
                count += self.exploreDecr(
                    idx + 1,
                    num,
                    arr
                )
                arr.pop()

        return count

