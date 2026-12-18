import argparse
import random
import sys
import time

from src.parsing import parse_file, PuzzleError
from src.n_puzzle import NPuzzle
from src.goal import snail_goal, format_state
from src.solvable import is_solvable
from src.generator import random_state, scramble
from src.heuristics import HEURISTICS
from src.solver import MODES, solve


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="npuzzle",
        description="Solve the N-puzzle (snail goal) with A* and its variants.")
    ap.add_argument("file", nargs="?",
                    help="puzzle file; if omitted, a random puzzle is generated")
    ap.add_argument("-s", "--size", type=int,
                    help="size N of the random puzzle (default 3)")
    ap.add_argument("-k", "--scramble", type=int, default=0, metavar="K",
                    help="random puzzle made with K random moves from the goal "
                         "(0 = full shuffle)")
    ap.add_argument("--seed", type=int, help="random seed, to replay a puzzle")
    ap.add_argument("-H", "--heuristic", choices=list(HEURISTICS), default="manhattan",
                    help="heuristic function (default: manhattan)")
    ap.add_argument("-m", "--mode", choices=list(MODES), default="astar",
                    help="search strategy: astar (f=g+h), uniform (f=g, bonus), "
                         "greedy (f=h, bonus) (default: astar)")
    ap.add_argument("-q", "--quiet", action="store_true",
                    help="do not print every intermediate state")
    ap.add_argument("-c", "--compare",action="store_true",
                    help="Compare all heuristics using A*")
    return ap


def check_args(ap: argparse.ArgumentParser, args: argparse.Namespace) -> None:
    if args.file and args.size is not None:
        ap.error("--size is only for random puzzles, not with a file")
    if args.file and (args.scramble or args.seed is not None):
        ap.error("--scramble and --seed are only for random puzzles")
    if args.size is not None and not 2 <= args.size <= 100:
        ap.error("--size must be between 2 and 100")
    if args.scramble < 0:
        ap.error("--scramble must be >= 0")
    if args.compare and args.mode != "astar":
        ap.error("--compare is only available with A*")


def compare_heuristics(start, goal, n):
    print("\n========== Heuristics comparison ==========\n")

    print(f"{'Heuristic':<15} {'Moves':<10} "
          f"{'Selected':<12} {'Memory':<12} {'Time (s)':<12}")

    print("-" * 61)

    for name, factory in HEURISTICS.items():
        h = factory(goal, n)

        t0 = time.perf_counter()
        result = solve(start, goal, n, h, "astar")
        elapsed = time.perf_counter() - t0

        if result is None:
            print(f"{name:<15} No solution")
            continue

        moves = len(result["path"]) - 1

        print(f"{name:<15} {moves:<10} "
              f"{result['selected']:<12} "
              f"{result['memory']:<12} "
              f"{elapsed:<12.6f}")


def main() -> int:
    ap = build_parser()
    args = ap.parse_args()
    check_args(ap, args)

    try:
        if args.file:
            puzzle = parse_file(args.file)
            n, start = puzzle.size, puzzle.taquin
            goal = snail_goal(n)
        else:
            n = args.size if args.size is not None else 3
            goal = snail_goal(n)
            rng = random.Random(args.seed)
            if args.scramble:
                start = scramble(goal, n, args.scramble, rng)
            else:
                start = random_state(goal, n, rng)
            puzzle = NPuzzle(n, start)
    except PuzzleError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1

    print(f"Heuristic: {args.heuristic} | mode: {args.mode} | size: {n}\n")
    print(f"{'=' * 10} Initial state:{'=' * 10}\n" + format_state(start, n) + "\n")
    print(f"{'=' * 10}Goal:{'=' * 10}\n" + format_state(goal, n) + "\n")

    if not is_solvable(start, goal, n):
        print("This puzzle is unsolvable.")
        return 0
    
    if args.compare:
        compare_heuristics(start, goal, n)
        return 0

    h = HEURISTICS[args.heuristic](goal, n)
    t0 = time.time()
    result = solve(start, goal, n, h, args.mode)
    elapsed = time.time() - t0

    if not args.quiet:
        print(f"{'=' * 10} Display steps {'=' * 10}\n")
        for i, state in enumerate(result["path"]):
            print(f"Step {i}:\n{format_state(state, n)}\n")
        print(f"{'=' * 10} End of display steps {'=' * 10}\n")
    print()
    print(f"Total states selected (time complexity) : {result['selected']}")
    print(f"Max states in memory (size complexity)  : {result['memory']}")
    print(f"Number of moves                         : {len(result['path']) - 1}")
    print(f"Search time                             : {elapsed:.5f} s")
    print()
    print(f"{'=' * 10}Final state:{'=' * 10}\n{format_state(result['path'][-1], n)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
