so, what's the plan?

find the mst weight.

then run through every edge
see if you can find the mst weight without it.
if yes,
    see if you can find the mst weight
    if the edge must be included.
    if you can, the edge is pseudocritical.
if no,
    the edge is critical.

collate these,
and return.