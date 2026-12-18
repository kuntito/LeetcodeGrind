class Solution:
    def sumPrefixScores(self, words: list[str]) -> list[int]:
        memo = {}
        res = []

        words = [(w, idx) for idx, w in enumerate(words)]
        words.sort()

        for idx in range(len(words)):
            w, og_idx = words[idx]
            score = 0
            for prefIdx in range(1, len(w) + 1):
                pref = w[:prefIdx]
                score += self.getScore(pref, memo, idx, words)

            res.append((score, og_idx))

        res.sort(key=lambda x: x[1])
        res = [x[0] for x in res]
        return res

    def getScore(self, pref, memo, startIdx, words):
        if pref in memo:
            return memo[pref]

        score = 0

        for idx in range(startIdx, len(words)):
            w, _ = words[idx]
            if w.startswith(pref):
                score += 1
            else:
                break

        memo[pref] = score
        return memo[pref]

arr = [
    ["abc","ab","bc","b"],
]
foo = arr[-1]
sol = Solution()
res = sol.sumPrefixScores(foo)
print(res)

