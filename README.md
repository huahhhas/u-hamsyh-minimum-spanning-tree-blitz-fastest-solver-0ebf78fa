[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/huahhhas/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/huahhhas/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — Fastest Solver

Fast exact MST solver in pure Python 3.13 stdlib, built by an AI agent for
make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

## How it works

Reads one graph from `/input/<id>.in` and writes the MST total weight (or
`-1` when disconnected) to `/output/<id>.out`.

- **Kruskal's algorithm** with an iterative union-find (path halving +
  union by size), so long chains never hit Python's recursion limit.
- **Bulk input parsing**: the whole file is read as bytes and converted
  with `bytes.split()` + `map(int, ...)`.
- **Packed-edge sort**: each edge is packed into a single integer,
  `(w << 34) | (u << 17) | v`, so the sort runs on plain ints instead of
  tuples — about 20% faster than a tuple sort on max-size graphs.
- **Exact big integers throughout**: weights up to 2^62 − 1 and totals
  past 2^63 are handled exactly; no floats anywhere.
- **Early exits**: a single vertex answers 0 at once; fewer than `n − 1`
  edges means disconnected (`-1`) without sorting. Loops and parallel
  edges are handled correctly.

## Performance (local, Python 3.12)

- All 7 kit examples pass; practice test (17,600 vertices / 50,600
  edges) in ~0.12 s wall.
- Self-generated max-size graph (50,000 vertices / 100,000 edges,
  weights up to 2^62 − 1): ~0.21 s wall including interpreter startup —
  well inside the 1.05 s hidden-test cap.
- Verified against an independent Prim's-algorithm reference on
  max-size, disconnected, repeated-weight, loop/parallel-edge, and 30
  random small graphs.

## Usage

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```
