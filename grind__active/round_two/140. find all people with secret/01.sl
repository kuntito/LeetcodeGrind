at a meeting time,
you want to pair the people who meet each other.

kinda like a graph.
you connect, and if anyone in the graph knows the secret.

everybody else does.
so, you start with two people.

they get an edge between them.
perhaps, i can create a mapping
for each graph and whether someone in it
knows the secret.

i'd keep adding edges.
and when i'm done.
whichever graphs have the secret

are the ones i'd add to the final set.

so, how would you create this graph?
union find.

each node is it's own parent.
then two nodes, we know their connected
when they see them.

the point is adding them to any existing connection.
so, we get both their roots.
if the same, they're already connected.
if not, we connect them.

then ask if either node knows the secret.
the concern now,
mapping each graph to the number of nodes, and whether
it knows the secret.

run through all the pairs meeting now.
track a tree for the connecting pairs.

use the union find logic.
where the hashmap node points to it's root parent

then another map for whether a root is in the tree.
every node you add to the tree is asked if it knows the secret.
if it does, it tells root at that instant.

so, at the end of it all.
run through every node.

ask if it's root knows the secret, if yes, voila.
