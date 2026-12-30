from collections import defaultdict

class Solution:
    def numberOfStableArrays(self, zero: int, one: int, limit: int) -> int:
        zerosLeft = zero
        onesLeft = one
        
        self.win = limit + 1
        
        arr = []
        seen = defaultdict(int)
        
        return self.explore(
            zerosLeft,
            onesLeft,
            arr,
            seen,
        )
        
        
    def explore(
        self,
        zerosLeft,
        onesLeft,
        arr,
        seen
    ):
        digWinStart = None
        if len(arr) > self.win:
            digWinStart = arr[-(self.win + 1)]
            seen[digWinStart] -= 1
            if seen[digWinStart] == 0:
                del seen[digWinStart]
                
        isWithinWindow = len(arr) >= self.win
        if isWithinWindow and len(seen) < 2:
            if digWinStart is not None:
                seen[digWinStart] += 1
            return 0
        
        if zerosLeft + onesLeft == 0:
            if digWinStart is not None:
                seen[digWinStart] += 1
            return 1

        count = 0
        if zerosLeft:
            arr.append(0)
            seen[0] += 1
            count += self.explore(
                zerosLeft - 1,
                onesLeft,
                arr,
                seen
            )
            arr.pop()
            seen[0] -= 1
            if seen[0] == 0:
                del seen[0]
            
        if onesLeft:
            arr.append(1)
            seen[1] += 1
            
            count += self.explore(
                zerosLeft,
                onesLeft - 1,
                arr,
                seen,
            )
            
            arr.pop()
            seen[1] -= 1
            if seen[1] == 0:
                del seen[1]
                
        
        if digWinStart is not None:
            seen[digWinStart] += 1
            
        return count

        
        
        


arr = [
    [
        1,
        1,
        2,
    ],
    [
        1,
        2,
        1,
    ],
    [
        3,
        3,
        2,
    ]
]
foo, bar, baz = arr[-1]
sol = Solution()

res = sol.numberOfStableArrays(foo, bar, baz)
print(res)