class Solution:
    def longestSquareStreak(self, nums: list[int]) -> int:
        longest = 0
        self.dim = len(nums)
        self.nums = nums

        nums.sort()

        self.memo = {}

        for idx in range(self.dim - 1, -1, -1):
            foo = self.explore(idx)
            if foo > longest:
                longest = foo
                
        print(self.memo)

        return -1 if longest == 1 else longest


    def explore(self, startIdx):
        nextNum = self.nums[startIdx] ** 2
        streak = 1
        for idx in range(startIdx + 1, self.dim):
            n = self.nums[idx]
            
            if n > nextNum:
                break
            elif n == nextNum:
                streak += self.memo[idx]

        self.memo[startIdx] = streak
        return self.memo[startIdx]


arr = [
    [4,3,6,16,8,2],
    [3,9,81,6561],
]
foo = arr[-1]
sol = Solution()
res = sol.longestSquareStreak(foo)
print(res)