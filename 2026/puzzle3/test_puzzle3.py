import unittest

from puzzle3 import count_rotated_squares, count_squares


class CountSquaresTests(unittest.TestCase):
    def test_examples(self):
        examples = [
            (
                ["#...#", ".....", ".....", ".....", "#...#"],
                1,
            ),
            (
                [".#..#", ".....", ".....", ".#..#", "....."],
                1,
            ),
            (
                [".....", ".....", ".##..", ".##..", "....."],
                1,
            ),
            (
                ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"],
                1,
            ),
            (
                ["#..#", ".##.", ".##.", "#..#"],
                2,
            ),
            (
                ["#...#", ".....", "..#.#", ".....", "#.#.#"],
                2,
            ),
            (
                [
                    "#...#..",
                    ".......",
                    "..#...#",
                    ".......",
                    "#...#..",
                    ".......",
                    "..#...#",
                ],
                2,
            ),
            (
                [".##..", ".##.#", ".....", "#.##.", "..##."],
                2,
            ),
            (
                ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"],
                5,
            ),
            (
                ["#####"] * 5,
                30,
            ),
        ]

        failures = []
        for rows, expected in examples:
            tree_map = [list(row) for row in rows]
            actual = count_squares(tree_map)
            if actual != expected:
                failures.append((rows, expected, actual))

        passed = len(examples) - len(failures)
        print(f"\nExamples passed: {passed}; failed: {len(failures)}")
        self.assertEqual(
            failures,
            [],
            "\n".join(
                f"Expected {expected}, got {actual} for map:\n"
                + "\n".join(rows)
                for rows, expected, actual in failures
            ),
        )

    def test_rotated_examples(self):
        examples = [
            (
                ["#...#", ".....", ".....", ".....", "#...#"],
                1,
            ),
            (
                [".#...", "....#", ".....", "#....", "...#."],
                1,
            ),
            (
                ["..#..", ".....", "#...#", ".....", "..#.."],
                1,
            ),
            (
                [
                    "....#..",
                    ".......",
                    "#......",
                    ".......",
                    "......#",
                    ".......",
                    "..#....",
                ],
                1,
            ),
            (
                [
                    "#..#..#",
                    ".......",
                    ".......",
                    "#..#..#",
                    ".......",
                    ".......",
                    "#..#..#",
                ],
                6,
            ),
            (
                [
                    "..#....",
                    "....#..",
                    ".#....#",
                    "...#...",
                    "#....#.",
                    "..#....",
                    "....#..",
                ],
                6,
            ),
            (
                ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"],
                5,
            ),
            (
                ["#######"] * 7,
                196,
            ),
        ]

        failures = []
        for rows, expected in examples:
            tree_map = [list(row) for row in rows]
            actual = count_rotated_squares(tree_map)
            if actual != expected:
                failures.append((rows, expected, actual))

        passed = len(examples) - len(failures)
        print(f"\nRotated examples passed: {passed}; failed: {len(failures)}")
        self.assertEqual(
            failures,
            [],
            "\n".join(
                f"Expected {expected}, got {actual} for map:\n"
                + "\n".join(rows)
                for rows, expected, actual in failures
            ),
        )


if __name__ == "__main__":
    unittest.main()
