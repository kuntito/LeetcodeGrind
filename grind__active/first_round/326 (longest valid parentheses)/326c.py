class Solution:
    def longestValidParentheses(self, s: str) -> int:
        open = '('
        close = ')'
        
        self.valids = set()
        
        stack = []
        for idx, ch in enumerate(s):
            if ch == open:
                stack.append(idx)
            elif ch == close:
                if stack:
                    openIdx = stack.pop()
                    
                    self.valids.add(openIdx)
                    self.valids.add(idx)
                
        longest = 0
        streak = 0    
        for idx, ch in enumerate(s):
            if idx in self.valids:
                streak += 1
            else:
                streak = 0
                
            if streak > longest:
                longest = streak
        
        return longest