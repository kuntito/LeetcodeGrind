class Solution:
    def brokenCalc(self, startValue: int, target: int) -> int:
        count = 0

        destinations = {startValue}
        while True:
            newDestinations = set()
            for v in destinations:
                if v == target:
                    return count

                newDestinations.add(
                    v * 2
                )
                newDestinations.add(
                    v - 1
                )
                
            destinations = newDestinations
            count += 1

        return count

arr = [
    [2, 3],
]
foo, bar = arr[-1]
sol = Solution()
res = sol.brokenCalc(foo, bar)
print(res)