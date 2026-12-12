var findLadders = function(beginWord, endWord, wordList) {
    // conver the words into a set for O(1) access
    const wordSet = new Set(wordList);
    if (!wordSet.has(endWord)) return [];

    

    const level = new Map();
    level.set(beginWord, 0);

    const parent = new Map();
    
    const queue = [beginWord];

    // three containers
    // one for level, i imagine, it's each level in bfs
    // one for parent, not sure what that does
    // and `queue` that holds the items to explore.
    //   how is `queue` different from level?

    let found = false;
    let depth = 0;

    while (queue.length > 0 && !found) {
        depth++;
        const size = queue.length;

        // yet another set.
        const visitedThisLevel = new Set();

        // run through every item in the queue
        // the queue grows during iteration, so `size`,
        // popping from the front and apppending to the back
        // ensures only the first `n` elements in the queue are addressed.
        for (let i = 0; i < size; i++) {
            const curr = queue.shift();
            // for each word in the queue,
            // for each character in each word
            // i replace with every character in the alphabet.
            // then ask if the new word formed is in the set.
            // if it is, i have a streak.
            //  but what does that tell me?
            for (let j = 0; j < curr.length; j++) {
                for (let c = 97; c <= 122; c++) {
                    const char = String.fromCharCode(c);
                    const nextWord = curr.slice(0, j) + char + curr.slice(j + 1);

                    // var isTriggered = false;
                    // if (nextWord === 'hot') {
                    //     isTriggered = true;
                    // }
                    if (wordSet.has(nextWord)) {
                        // console.log(nextWord);
                        
                        // the next step, we have a match, okay?
                        // now, if `level` does not have the new word
                        // give the new word to level, assign it a value depth.
                        // then we record that the new word was visited in this level.
                        // then add the word to the queue.
                        //  so three data structures take up the new word.
                        // level, a map that points the new word to it's depth.
                        // visitedThisLevel, that tells us this word has been seen in this level.
                        //   whatever level is.
                        // then the queue.
                        // my guess is the word will be explored later.
                        if (!level.has(nextWord)) {
                            level.set(nextWord, depth);
                            visitedThisLevel.add(nextWord);
                            queue.push(nextWord);
                        }

                        // now, at this point, we're guaranteed the word is in the queue.
                        // and of course the word's depth matches the current depth.
                        // why wouldn't that be the case. well, if you didn't add the new word in this scope.
                        // then it'd wouldn't have the depth
                        //  
                        if (level.get(nextWord) === depth) {
                            // if (isTriggered) {
                            //     console.log("got here");
                            // }
                            
                            if (!parent.has(nextWord)) parent.set(nextWord, []);
                            parent.get(nextWord).push(curr);
                            if (nextWord === endWord) found = true;
                        }
                    }
                }
            }
        }        
        console.log(visitedThisLevel);
        
        for (const w of visitedThisLevel) wordSet.delete(w);
    }


    const res = [];
    if (found) {
        const dfs = (word, path) => {
            if (word === beginWord) {
                res.push([...path].reverse());
                return;
            }
            if (parent.has(word)) {
                for (const p of parent.get(word)) {
                    path.push(p);
                    dfs(p, path);
                    path.pop();
                }
            }
        };
        dfs(endWord, [endWord]);
    }
    return res;
};

const res = findLadders(
    "hit",
    "cog",
    ["hot","dot","dog","lot","log","cog"],
);

for (const x of res) {
    console.log(x);
}