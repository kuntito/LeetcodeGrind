i want to turn one word into another.

to do so, i can modify it's characters.

i can add to it
i can remove from it
i can replace any

the question is what's the least amount of moves
needed to make this transformation.

well, it's all relative, innit.

let's name the words, so it's easier to work with.
the word that can change, i'd call `loki`
the one i want to become, i'd call `target`

so Loki wants to become target
and has to change shape.

what are the starting conditions.
well, three
if we're looking at just character length

why is character length a good starting point?
it's simplest to think about.

fair.

loki could have less characters than target,
in which case, we'd have to add some.

loki could have the same characters as target,
in which case, we might have to replace

loki could have more characters than target,
in which case, we have to reduce.

so, let's address each a time.

if loki has less characters
we have to add.

but where?
let's use an example.

say Loki is `abc`
and target is `abcd`

in this case, loki needs to add a `d`
i know this because i can see the abc match in both strings.

what if it wasn't so smooth.

say Loki is `adb`
and target remains `abcd`

i know, i still have to add one character.
but where?

well, i already have 'a' at the start,
why not conclude with `d`

so, loki becomes `adbd`
okay, now what, we'd need to replace

`db` with `bc` which is 2 reaplcements
one addition.

a total of three.

so, can that transformation be shorter.
well, we know we have to add
however, there's no point adding at the start
since it already has what we want.

so, the end fits nicely.
what if we replaced first.

or deleted.

perhaps, the base question,
is what's the next best step.

for a shorter string
or really, any string, you have three options.

given this, what's the next best thing to do.

do i add,
do i subtract,
do i replace

adding is most obvious when everything else matches
and we're short some characters.

so adding should come last.

the aim should be to use
subtract and replace to make
the characters matching.

replace is probably the simplest to write
since you simply compare characters in both strings.

not sure, that's reason enough to dismiss it.
delete is useful, when there's a matching sequence in both strings.

`
i'd say the longest common subsequence in both strings.
then use that to count the steps.
any omitted characters are dropped.


`