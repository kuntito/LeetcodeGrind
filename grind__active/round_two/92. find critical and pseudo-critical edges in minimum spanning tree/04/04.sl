okay, here we go again.

i want to explore every MST
from a graph.

i'd explore every node.

each node, i want to connect the closest node it has.
if there are competing closest nodes.

i'd have to explore all of them,
so, the paths diverge.

at the end of each path,
i'd have the list of edges that make up the MST.

then what?
you want to collate all MST edges.
perhaps, it's simpler to just append them to a map.

so, the map holds the compressed data.
this edge appeared in `n` MSTs

then i'd need to know how many unique MSTs
so, i can tease apart the critical and pseudocritical edges.

so, how do you intend to explore every node.

at each node, you ask, 
what's the closest node
i don't know about.

and you keep doing that till you hit
all nodes.

the graph guarantees all nodes are connected from the jump.
the tricky bit is, if there's two closest nodes.

then what, a loop?
pick one, see what happens.
pick another one, see what happens.