from collections import defaultdict

class Solution:
    def findLadders(
        self,
        beginWord: str,
        endWord: str,
        wordList: list[str]
    ) -> list[list[str]]:
        wordMap = self.getWordMap(wordList, beginWord)
        
        self.shortest = []
        self.beginWord = beginWord
        
        # for entry in wordMap.items():
        #     print(entry)
        
        self.explore(endWord, wordMap, set(), list())
        
        return [s[::-1] for s in self.shortest]
    
    def explore(self, curWord, wordMap, seen, seq):
        if curWord == self.beginWord:
            seqClone = seq[::] + [self.beginWord]
            if not self.shortest or len(seqClone) < len(self.shortest[0]):
                self.shortest = [seqClone]
            elif len(seqClone) == len(self.shortest[0]):
                self.shortest.append(seqClone)
            return
        if curWord in seen:
            return
        seen.add(curWord)
        seq.append(curWord)
        
        for nextWord in wordMap[curWord]:
            self.explore(nextWord, wordMap, seen, seq)
            
        seen.remove(curWord)
        seq.pop()
    
    
    def getWordMap(self, wordList, beginWord):
        hasBeginWord = False
        wordMap = defaultdict(set)
        
        for wordOne in wordList:
            if wordOne == beginWord:
                hasBeginWord = True
            for wordTwo in wordList:                
                if self.isDifferByOne(wordOne, wordTwo):
                    wordMap[wordOne].add(wordTwo)
                    wordMap[wordTwo].add(wordOne)
            
            
        
        if not hasBeginWord:
            for word in wordList:
                if self.isDifferByOne(word, beginWord):
                    wordMap[beginWord].add(word)
                    wordMap[word].add(beginWord)
                    
        return wordMap
    
    def isDifferByOne(self, wordOne, wordTwo):
        count = 0
        for chOne, chTwo in zip(wordOne, wordTwo):
            if chOne != chTwo:
                count += 1
                if count > 1:
                    break
                
        return count == 1
    
arr = [
    ["hit", "cog", ["hot","dot","dog","lot","log","cog"]],
    ["a", "c", ["a","b","c"]],
    ["lost", "miss", ["most","mist","miss","lost","fist","fish"]],
]
foo, bar, baz = arr[-1]
sol = Solution()
res = sol.findLadders(foo, bar, baz)
print(res)