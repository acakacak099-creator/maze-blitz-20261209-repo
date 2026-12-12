#!/usr/bin/env python3
"""64-Maze Blitz: fast exact shortest-path solver for batches of grid mazes.

Reads the single batch file from /input/<id>.in (or standard input when
no input directory is present, for the listing's sample check) and writes
one answer per maze to /output/<id>.out (or standard output). The input
and output directories come from MAKEFUN_INPUT_DIR and
MAKEFUN_OUTPUT_DIR when the harness sets them, else /input and /output.

Method: breadth-first search, layer by layer, over a flat grid padded with
walls, so neighbour checks need no bounds tests. Visited cells are
overwritten with '#' in the grid itself, so one comparison per neighbour
covers both the wall test and the visited test. The search stops the moment
'E' is reached. Only the Python 3.13 standard library is used, the output is
deterministic, and nothing is read from standard input in grading mode.
"""

import os
import sys

WALL = 35  # ord('#')


def solve_maze(grid, w, s, e):
    """Shortest S->E step count in a wall-padded flat grid, or -1.

    grid is a bytearray of length (rows + 2) * w; s and e are flat indices.
    Neighbours are u-1, u+1, u-w, u+w: the padding is all walls, so no
    index can step outside the grid or into another row. Visited cells are
    overwritten with '#' (35), which also marks 'S' itself visited.
    """
    g = grid
    wall = WALL
    g[s] = wall
    cur = [s]
    d = 0
    while cur:
        d += 1
        nxt = []
        ap = nxt.append
        for u in cur:
            a = u - 1
            if g[a] != wall:
                if a == e:
                    return d
                g[a] = wall
                ap(a)
            a = u + 1
            if g[a] != wall:
                if a == e:
                    return d
                g[a] = wall
                ap(a)
            a = u - w
            if g[a] != wall:
                if a == e:
                    return d
                g[a] = wall
                ap(a)
            a = u + w
            if g[a] != wall:
                if a == e:
                    return d
                g[a] = wall
                ap(a)
        cur = nxt
    return -1


def solve_all(data):
    """Solve every maze in a batch; return the answers as one text block."""
    lines = data.split(b"\n")
    i = 0
    t = int(lines[i])
    i += 1
    out = []
    for _ in range(t):
        sp = lines[i].find(b" ")
        r = int(lines[i][:sp])
        c = int(lines[i][sp + 1:])
        i += 1
        w = c + 2
        pad = b"#" * w
        parts = [pad]
        for _ in range(r):
            row = lines[i]
            i += 1
            parts.append(b"#" + row + b"#")
        parts.append(pad)
        grid = bytearray(b"".join(parts))
        s = grid.find(b"S")
        e = grid.find(b"E")
        if s < 0 or e < 0 or s == e:
            raise ValueError("maze without one S and one E on different cells")
        out.append(str(solve_maze(grid, w, s, e)))
    return "\n".join(out) + "\n"


def main():
    # The harness mounts the case at /input and /output in the grader, and
    # hands the same paths to the entry through MAKEFUN_INPUT_DIR and
    # MAKEFUN_OUTPUT_DIR (on the process driver those point at host
    # directories, so the literals alone would miss them).
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_path = None
    out_path = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            out_path = os.path.join(out_dir, name[:-3] + ".out")
            break
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        result = solve_all(data)
        with open(out_path, "wb") as f:
            f.write(result.encode("ascii"))
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve_all(data))


if __name__ == "__main__":
    main()
