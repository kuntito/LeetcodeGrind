a palindrome has duplicates of each character,
except at most one.

so count every character.
once done.

you'd need `k` pots.

for each pot, pick 2 of the same character,
till nothing left.

if there's single characters left.
put each one in a pot.

if you can't exhaust all characters you can't form a `k` palindromes.

and how would this look like in code.
well, counter, the put the kv pairs in a list.

yeah, how do you write the final case.

tbf, the hardest core way is, number of singles shouldn't exceed `k`
and frankly, for each i in k,

give each one the singles.

give the 