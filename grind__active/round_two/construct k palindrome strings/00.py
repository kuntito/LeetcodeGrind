class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        counter = {}

        for ch in s:
            counter[ch] = counter.get(ch, 0) + 1


        doubles = 0
        singles = 0

        for ch, count in counter.items():
            dubs, sings = divmod(count, 2)

            doubles += dubs
            singles += sings

        if singles > k:
            return False

        unhandledPals = k - singles

        return doubles >= unhandledPals or doubles * 2 == unhandledPals 
    
arr = [
    [        
        "qlkzenwmmnpkopu",
        15,
    ],
    [
        "ibzkwaxxaggkiwjbeysz",
        15,
    ]
]
foo, bar = arr[-1]
sol = Solution()
res = sol.canConstruct(foo, bar)
print(res)