import subprocess
import unittest
from pathlib import Path

from src.goal import snail_goal
from src.heuristics import HEURISTICS
from src.parsing import parse_file
from src.solver import solve

GOAL = (1, 2, 3, 8, 0, 4, 7, 6, 5)
MAP = "maps/valid/3x3.txt"


class TestSolver(unittest.TestCase):
    def test_snail(self):
        self.assertEqual(snail_goal(3), GOAL)
        self.assertEqual(snail_goal(4), (1, 2, 3, 4, 12, 13, 14, 5,
                                         11, 0, 15, 6, 10, 9, 8, 7))

    def test_solved(self):
        result = solve(GOAL, GOAL, 3, HEURISTICS["manhattan"](GOAL, 3))
        self.assertEqual(result, {"path": [GOAL], "selected": 1, "memory": 1})

    def test_one_move(self):
        start = (1, 2, 3, 0, 8, 4, 7, 6, 5)
        for name in ("manhattan", "misplaced", "linear"):
            with self.subTest(heuristic=name):
                h = HEURISTICS[name](GOAL, 3)
                self.assertEqual(h(GOAL), 0)
                self.assertEqual(h(start), 1)
                result = solve(start, GOAL, 3, h)
                self.assertEqual(result["path"], [start, GOAL])
                self.assertEqual(result["selected"], 2)
                self.assertEqual(result["memory"], 4)
