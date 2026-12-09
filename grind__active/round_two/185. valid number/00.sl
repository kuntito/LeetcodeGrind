i'm given a string and want to find out if it's a number.

a number can start with a `-` or a `+`
and end with an exponent. `exx`

a number can be a decimal.
and the bookend zeros can be avoided.

i.e. `.3` and `3.` are valid integers
as well as `3.4`

so, to start.
check if it starts with a operator.

check if it ends with an exponent.
anything in between should fit the description of a number.