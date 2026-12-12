# MST Blitz — blocked Kruskal with a C-level filter

[![bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/indrazif/makefun-mst-pip12/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/indrazif/makefun-mst-pip12/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Bounty: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

`main.py` (Python 3.13, standard library only) reads the graph from `/input/<id>.in` and writes the exact
MST weight, or `-1`, to `/output/<id>.out`.

## How it works

1. One `read().split()` and one `map(int, ...)` over the whole file; Python ints keep weights up to 2^62 - 1
   and the total (past 2^63) exact.
2. A vertex on no edge proves the graph disconnected: endpoints are marked in a `bytearray` with a C-level
   `map(setitem)`, and `-1` is written without sorting anything.
3. Edge indices are sorted by exact integer weight (`sorted(range(m), key=W.__getitem__)`).
4. Kruskal runs inside a function (fast locals) with path halving and union by size, and stops at n - 1
   tree edges.
5. Edges are walked in blocks of 2048. When a block is mostly rejected and more than half of the merges
   are done, the parent array is flattened by pointer jumping (`list(map(P.__getitem__, P))`). Then every
   remaining edge whose ends already share a root is dropped with `itertools.compress` at C speed, so
   the Python loop only sees edges that can still join two trees. This pays off on dense graphs and
   graphs with many repeated edges.

## Tests

The solver was checked against an independent plain-Kruskal reference on 472 graphs: 400 small random
graphs, 60 medium graphs with 9k–30k edges and heavy weight ties, `1 0`, `2 0`, and 10 large graphs shaped
like the hidden suite (dense 390-vertex, weights 1/2/3, long chain, star, isolated vertex, loops and
repeats at 2^53–2^54, zeros and giants, two components, 50k/100k random). All 472 match.
