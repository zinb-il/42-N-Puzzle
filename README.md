# N-Puzzle

Solves the N-puzzle (snail goal) with A* and its variants. Python 3.10+, no dependency.

## Usage
    make                      # builds the ./npuzzle launcher
    ./npuzzle maps/valid/3x3.txt                  # from a file
    ./npuzzle -s 4 --seed 1 -H linear             # random 4x4 (full shuffle)
    ./npuzzle -s 5 -k 30 -q                       # random 5x5, 30 random moves from the goal
    ./npuzzle maps/valid/3x3.txt -m greedy        # bonus: greedy search
    make test    # valid maps accepted, invalid maps rejected
    make demo    # a few runs for the defense

| Option | Meaning |
|---|---|
| `-H manhattan\|misplaced\|linear` | heuristic (all admissible) |
| `-m astar\|uniform\|greedy` | f = g+h, f = g, f = h |
| `-s N`, `-k K`, `--seed S` | random puzzle: size, scramble moves, seed |
| `-q` | do not print each step |
| `-c`, `--compare` | Compare all three heuristics using A* |

## Layout
- `src/parsing.py` : file reader/validator
- `src/goal.py` : snail goal, display
- `src/solvable.py` : solvability (parity invariant)
- `src/generator.py` : neighbors, random puzzles
- `src/heuristics.py` : manhattan, misplaced tiles, linear conflict
- `src/solver.py` : A* / uniform-cost / greedy (weights on g and h)

