# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/acakacak099-creator/maze-blitz-20261209-repo/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/acakacak099-creator/maze-blitz-20261209-repo/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python 3.13 (standard library only) exact shortest-path solver for
batches of up to 64 grid mazes. `main.py` reads the batch from
`/input/<id>.in` and writes one answer per maze to `/output/<id>.out`: the
fewest 4-directional steps from `S` to `E`, or `-1` when unreachable.

Method: breadth-first search, layer by layer, over a flat grid padded with
walls, so neighbour checks need no bounds tests; the search stops the moment
`E` is reached. Runs well inside the 0.75 s per-test cap on the public
practice test (~212,000 cells).

## Local test

```sh
python3 main.py < sample.txt   # sample from the bounty listing
```
