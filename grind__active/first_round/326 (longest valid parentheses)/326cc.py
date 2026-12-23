class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack = [-1]
        longest = 0

        for idx, ch in enumerate(s):
            if ch == '(':
                stack.append(idx)
            else:
                stack.pop()
                if stack:
                    curLen = idx - stack[-1]
                    if curLen > longest:
                        longest = curLen
                else:
                    stack.append(idx)

        return longest
    
arr = [
    "(()",
]
foo = arr[-1]
sol = Solution()

res = sol.longestValidParentheses(foo)
