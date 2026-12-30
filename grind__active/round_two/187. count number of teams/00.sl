okay, what we doing here?

i have a a list of numbers.

i want to count every seq of 3 items.

that are strictly increasing or strictly decreasing.

in that sense, 

each number has two paths.
moving forward,

a bigger number
a smaller number

and a way to count how many numbers seen.

so, say you pick one number,
you explore the next index.

if smaller, you've established a pattern.

then you want to find another smaller number.

say, you have 

`5, 4, 3, 2`

you pick 5, get 4, you're looking for less.

i think it's simpler if you separate the paths.

one function seeks smaller numbers.
another one seeks bigger ones.

so, say you have 5, you check 4, you check 3
you check 2.

so the recursive call, starts at one index, and
checks every other index.

and so on and so forth.

so the call needs to know how many items seen.
either that, or you can use an array, innit.

fair.

so you just wanna return 1 when the array is equal to 3.

works, but not optimal.

what exactly is the case.
how can you memoize this?

well, if you have the same prev num, same start index and same len of array,
i guess you can memo.

let's see.