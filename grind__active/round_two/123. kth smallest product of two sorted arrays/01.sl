i have two arrays, they contain numbers.

the numbers in both arrays, are sorted in ascending order.

my task, is to tell you the kth smallest product i can form
choosing one number from each array.

so, how would this go?

i'd say, pick the smallest number you can find
from the start of either array.

that's the smallest, 
so, it has to be part of the first smallest product.

so, how do you find it's partner.
well, there's three cases.

the number we pick:
    could be negative,
    could be zero,
    could be positive

i have a feeling the treatment is not the same.

if the number is negative,
i want the biggest number in the next array.

however, define biggest?
what do you mean?

say, the first number is `-1`

and the second array is [-1, -2, -3, -4]
the biggest, is `-1`

so, that's the number you want.
okay, and if you had, [-1, -2, -3, +4]
thenm you'd take `+4` as the biggest.

is that the math?
yeah, and it checks out.

is the initial decision true?
is the smallest number always part of the smallest product?

let's run with it, see what happens.

okay, so, if the smallest number is negative,
pick the biggest number from the next array.

what if the smallest number is positive?
then get the smallest number in the next array.

positive numbers increase their partner,
so they want the smallest ones.

negative numbers reduce their partner,
so they want the biggest ones.

okay, and if the smallest number is zero.

then just record zero.
it wouldn't matter what's on the other side.

okay, so, once we pick a product.
what happens next.

i'd say you'd approach every number.
say, first pick is negative.

you find the biggest in the other side.
get the product, move to the next biggest.

and you keep going.
till when?

do we cover all the numbers,
well, yeah.

you have to.
the alternative is, a number bigger than you
and the other numbers.

well, i don't know about that one.
if i'm a negative number, 
the next best pick is either a bigger negative
or a positive number.

if bigger negative, it can't do better than me.
if positive, can it do better than me?
well, not really.

since i'd explore all the negatives first.
the positives would only have positives to work with.

fair.

so, explore all positive numbers.
then remove that number from the queue.

again, ask, who's the smallest number...

and if it was positive, same math.
explore onwards, the only other numbers to explore are bigger than you.

so, can you write the code.
i think so.

hold on, how does it end.

if i have 
[1, 2]
[1, 2, 3]

i'd do 1 with everybody, then have:

[2]
[1, 2, 3]

yeah, 
it ends when either array has only one element left.

actually when one array goes empty.
the case above, takes another 1
[2]
[2, 3]

then a 2.
[]
[2, 3]

now, we done.


okay, so the code.
to get the items in O(1)

i'd reverse the list.

then the condition is while both lists have elements.

then we decide which element to pop.
once you pop it.

if the number is negative.

you explore the other array in decreasing order.
if positive, explore in increasing order.

that might need it's own helper.
once done exploring the element, pop it.

track k as you go along.
return the kth product if you reach it.

well, we're guaranteed to find the kth element.
so, it never really ends.

or rather, the function ends when you find the kth element.

and ends the loop too.

// FIXME
yeah, my assumptions were wrong.
it's not necessarily the smallest number in both arrays.

    [
        [-2,-1,0,1,2],
        [-3,-1,2,4,5],
        3,
    ]

consider this.

in the first array,
the smallest number, `-3` would pair with `2`

and get `-6`

meanwhile, the smallest number in the next array.
`-2` would pair with `5`
and get `-10`

so, really, the question you're asking is
what's the next smallest product.

it's still the same question
but fine tuned.

you ask the question,
as though you picked the smallest from each array.

* if i pick the smallest in nums1, what's the smallest product i can get.
* if i pick the smallest in nums2, what's the smallest product i can get.

whichever is smaller is what determines my choice.
then i decide what to do after.

the question now, is how do i know when to drop a number.
yeah, i see why it's a leetcode hard.