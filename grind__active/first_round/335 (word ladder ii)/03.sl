according to leetcode unlocked.

the idea is for you explore the paths in layers.

the first layer only has the begin word.
for that word.

you see how many different words it can form.
that exist in the word list.

those words become the next layer.
now, for each next word you find, you store it's parent too.

the moment you hit a word equal to end word.
you stop the iteration.

actually, you finish the level, then stop iteration.
now at this point.

you know all the levels.

what he then does is from end word.
he goes through each parent.

till he hits begin word, tracking the intermediaries
as he goes.

that's the essence of it.
why it didn't get a TLE on geeks for geeks is beyond me.

lemme write it see what happens.