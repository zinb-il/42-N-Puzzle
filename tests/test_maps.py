import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.goal import snail_goal
from src.heuristics import HEURISTICS
from src.parsing import parse_file
from src.solver import solve


def run_map(path):
    return subprocess.run(
        ["./npuzzle", path],
        capture_output=True,
        text=True,
        timeout=10
    )


class TestMaps(unittest.TestCase):

    def check_error(self, path):
        p = run_map(path)
        self.assertEqual(p.returncode, 1)
        self.assertIn("Error:", p.stderr)
        self.assertNotIn("Traceback", p.stderr)

    def test_long_integer(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "big.txt"
            path.write_text("9" * 5000)
            self.check_error(path)

    def test_invalid_files(self):
        files = list(Path("maps/invalid").glob("*.txt"))
        self.assertTrue(files)

        for path in files:
            with self.subTest(file=path):
                self.check_error(path)

    def test_valid_files(self):
        files = list(Path("maps/valid").glob("*.txt"))
        self.assertTrue(files)

        for path in files:
            with self.subTest(file=path):
                p = run_map(path)
                self.assertEqual(p.returncode, 0, p.stderr)

                if "unsolvable" in path.name or path.name == "4x4_aligned.txt":
                    self.assertIn("This puzzle is unsolvable.", p.stdout)
                    self.assertNotIn("Step 0:", p.stdout)
                else:
                    self.assertIn("Step 0:", p.stdout)
                    self.assertIn("Final state:", p.stdout)

    def test_paths(self):
        goal = snail_goal(3)

        cases = [
            ("astar", "manhattan"),
            ("astar", "linear"),
            ("astar", "misplaced"),
            ("uniform", "manhattan"),
            ("greedy", "manhattan")
        ]

        for name in ("3x3.txt", "3x3_messy.txt"):
            start = parse_file("maps/valid/" + name).taquin

            for mode, h in cases:
                with self.subTest(file=name, mode=mode, heuristic=h):
                    heuristic = HEURISTICS[h](goal, 3)
                    path = solve(start, goal, 3, heuristic, mode)["path"]

                    self.assertEqual(path[0], start)
                    self.assertEqual(path[-1], goal)

                    if mode != "greedy":
                        self.assertEqual(len(path) - 1, 15)

                    for a, b in zip(path, path[1:]):
                        i = a.index(0)
                        j = b.index(0)

                        distance = abs(i // 3 - j // 3) + abs(i % 3 - j % 3)
                        self.assertEqual(distance, 1)

                        expected = list(a)
                        expected[i], expected[j] = expected[j], expected[i]

                        self.assertEqual(tuple(expected), b)