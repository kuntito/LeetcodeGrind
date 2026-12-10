i want to find a list.

a list of sequences.
where each sequence has the same number of steps.

each sequence contains words.
distinct words.

however, every sequence ends with the same word.
and starts with the same word.

the idea is every word differs from the next
by exactly one letter.

and it keeps going till it reaches the final word.

so, what do i know.
i have a list of words.

my goal is to find all the shortest sequences
from that list.

what are the shortest ways i can go
from first word to last word.

and point of note,
the first word might not be in the list.

i must assume it exists.

however, the last word must be in the list.
else, i can't form any sequence.

in which case, i return an empty list.

and how would you approach this?
i'd start with the final word.

and see how many words are one letter away.
and for each one, ask the same question.

keeping track of the trail,
so i don't go in circles.

but how do you know if it's the shortest
sequence.

well, for now.
i can't say i do.

what i can do,
is track the length of every sequence i find.
and keep the shortest ones.

discarding any longer ones.
so, this should work.

yeah.

i suspect a TLE though.
write first, see what happens.

it helps if you prebuild a map.
where each word knows how many words are one letter away.

the default is a n squared iteration.
where each word compares to every other word.

let's have it.
