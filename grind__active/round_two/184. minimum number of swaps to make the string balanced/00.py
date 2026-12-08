class Solution:
    def minSwaps(self, s: str) -> int:
        level = [list(s)]
        levelCount = 0
        
        while True:
            newLevel = []
            for chars in level:
                if self.is_valid(chars):
                    return levelCount
                
                newLevel.extend(self.get_swaps(chars))
                
            levelCount += 1
            level = newLevel
                
    def get_swaps(self, chars):
        # what's a swap?
        # you exchange every left with every right
        # so step one is get every left index
        # get every right index.
        
        # do an n2
        res = []
        
        l, r = '[', ']'
        leftIndices = []
        rightIndices = []
        
        for idx, ch in enumerate(chars):
            if ch == l:
                leftIndices.append(idx)
            elif ch == r:
                rightIndices.append(idx)
                
        for l_idx in leftIndices:
            for r_idx in rightIndices:
                chars[l_idx], chars[r_idx] = chars[r_idx], chars[l_idx]
                res.append(chars[::])
                chars[l_idx], chars[r_idx] = chars[r_idx], chars[l_idx]
                
        return res
                
    def is_valid(self, chars):
        arr = []
        l, r = '[', ']'
        
        for ch in chars:
            if ch == r:
                if arr and arr[-1] == l:
                    arr.pop()
                else:
                    return False
            elif ch == l:
                arr.append(ch)
                
        return len(arr) == 0
    
arr = [
    "]]][[[",
    "[]",
    "][][",
]
foo = arr[-1]
sol = Solution()
res = sol.minSwaps(foo)
print(res)