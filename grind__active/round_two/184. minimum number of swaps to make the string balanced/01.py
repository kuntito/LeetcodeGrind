class Solution:
    def minSwaps(self, s: str) -> int:
        l, r = '[', ']'

        count = 0
        maxCount = 0

        for ch in s:
            if ch == l:
                count -= 1
            elif ch == r:
                count += 1

            if count > maxCount:
                maxCount = count

        return (maxCount + 1) // 2