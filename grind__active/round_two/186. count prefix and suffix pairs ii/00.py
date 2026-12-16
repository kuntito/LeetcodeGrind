from typing import List


class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        count = 0
        memo = {}

        dim = len(words)
        for idxOne in range(dim):
            wordOne = words[idxOne]
            for idxTwo in range(idxOne + 1, dim):
                wordTwo = words[idxTwo]
                mitem = (wordOne, wordTwo)
                if mitem not in memo:
                    memo[mitem] = 0

                if self.isPrefixAndSuffix(wordOne, wordTwo):
                    memo[mitem] = 1

                count += memo[mitem]

        return count

    
    def isPrefixAndSuffix(self, uno: str, dos: str):
        return dos.startswith(uno) and dos.endswith(uno)
    
arr = [
    
]