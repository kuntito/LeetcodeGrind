from collections import defaultdict

class Solution:
    def findLadders(
        self,
        beginWord: str,
        endWord: str,
        wordList: list[str]
    ) -> list[list[str]]:
        
        level = {beginWord}
        seen = set()
        
        wordSet = set(wordList)
        wordParent = defaultdict(list)
        
        foundShortest = False
        
        while level:
            
            newLevel = set()
            for curWord in level:                
                if curWord in seen: continue
                seen.add(curWord)
                
                for candidate in self.getNextWords(curWord, wordSet, seen, level):
                    newLevel.add(candidate)
                    wordParent[candidate].append(curWord)
                    
                    if candidate == endWord:
                        foundShortest = True
            
            if foundShortest:
                break
            

            level = newLevel

        # print(wordParent)


        self.res = []
        self.beginWord = beginWord
        self.endWord = endWord
        self.wordParent = wordParent
    
        
        self.explorePath(endWord, [])
        
        return self.res
    
    def getNextWords(self, curWord, wordSet, seen, level):
        lower_alphabet = "abcdefghijklmnopqrstuvwxyz"
        
        dim = len(curWord)
        for idx in range(dim):
            for ch in lower_alphabet:
                nextWord = curWord[:idx] + ch + curWord[idx + 1:]
                
                if nextWord in seen or nextWord in level: continue
                
                if nextWord in wordSet:
                    yield nextWord
                
    
    def explorePath(self, curWord, path):
        path.append(curWord)
        
        if curWord == self.beginWord:
            self.res.append(
                path[::-1]
            )
            path.pop()
            return
        
        for par in self.wordParent[curWord]:
            self.explorePath(par, path)
            
        path.pop()
        
arr = [
    ["lost", "miss", ["most","mist","miss","lost","fist","fish"]],
    ["a", "c", ["a","b","c"]],
    ["hit", "cog", ["hot","dot","dog","lot","log","cog"]],
]
foo, bar, baz = arr[-1]
sol = Solution()
res = sol.findLadders(foo, bar, baz)
print(res)