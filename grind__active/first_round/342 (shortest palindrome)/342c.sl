okay, the shortest palindrome i can form
if i can only add characters to the start of the string.

what does this mean?
a palindrome is a string, and there's a symmetry
to how it's characters are lined up.

the first and last characters are the same.
the second and second to the last characters are the same.
and the pattern continues.

till when.

let's examine it.
the smallest palindrome
has a single character.

say:
`a`

the first character, is the last character
and:

`aa`
the first character, is the same as the last character
and ...

well, i guess the symmetry is
if you could place two pointers
at the start and end of a palindrome.
where they moved toward each other
one character at a time.

they would always point to the same character.
and naturally, the movement stops,
when they meet.

so, the definition is baked into the algorithm.
so, how's that relevant to this question.

i'm given a string.
and want to find a palindrome.

now, the palindrome is either the string, as is.
or, something i formed by adding characters
to the start of the string.

so, the gist is, this is a string.
get me a palindrome from this.

if the string is already a palindrome,
return that.
if not, add characters till it becomes a palindrome and return that.

the "shortest" in the question,
i don't know if it's necessary.

perhaps, it is.
but by definition, if you don't have a palindrome,
and keep adding characters till you have one.
you'd then have the shortest palindrome.

would you not?
probably.

so, how would this go.
the hard bit is asking,
if the original is not a palindrome
what's the nearest palindrome i can form?

way i see it.
still two pointers.

the right pointer lives on the last character.
the first pointer lives on the first character
or on an imaginary character.

the logic here
is the palindrome has to have the same start and end
as we move the pointers.

for a string already a palindrome,
if you put the pointers and run the algo, it'd just work.

but consider `ab`
this is already not a palindrome.

but i know if it must be.
the first character needs to be a `b`
so i invent one, and place the left pointer there.

so i can have a left pointer at `-1`
right pointer at `1`
and they'd move to each other.

the right pointer can move easy.
the left pointer can only move if the next character
is the same as the now, right pointer character.
if not, it has to invent another character.

in our case, they both move to `0`
so.. the same.

however consider.
`acd`

imaginary left gets a `d`, left pointer is `-1`
right pointer is `2`

right moves to `1`, sees a `c`

left wants to move to `0`
but sees an `a`, what happens?
it invents it's own `c`

i see the plot.
now, how do you code this?