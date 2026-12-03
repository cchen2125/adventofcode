import unittest

from puzzle2 import calc_rearranged_steps, calc_steps, count_key_totals


POSITION_MAP = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6,
}


class CalcStepsTests(unittest.TestCase):
    def test_roygbv(self):
        program = [POSITION_MAP[color] for color in 'roygbv']
        self.assertEqual(calc_steps(program, start_pos=1, max_pos=6), 11)

    def test_vbgyor(self):
        program = [POSITION_MAP[color] for color in 'vbgyor']
        self.assertEqual(calc_steps(program, start_pos=1, max_pos=6), 30)

    def test_vvvvvv(self):
        program = [POSITION_MAP[color] for color in 'vvvvvv']
        self.assertEqual(calc_steps(program, start_pos=1, max_pos=6), 35)


class CountKeyTotalsTests(unittest.TestCase):
    def test_counts_each_key_occurrence(self):
        split_input = [1, 2, 1, 3, 2, 1]
        keys = ['r', 'o', 'y', 'g']

        self.assertEqual(
            count_key_totals(split_input, keys),
            {'r': 3, 'o': 2, 'y': 1, 'g': 0},
        )


class CalcRearrangedStepsTests(unittest.TestCase):
    keys = ['r', 'o', 'y', 'g', 'b', 'v']

    def assert_rearranged_distance(self, program, expected_distance):
        split_input = [POSITION_MAP[color] for color in program]
        self.assertEqual(
            calc_rearranged_steps(split_input, len(self.keys), self.keys),
            expected_distance,
        )

    def test_vrvbvg(self):
        self.assert_rearranged_distance('vrvbvg', 33)

    def test_groovyyoyo(self):
        self.assert_rearranged_distance('groovyyoyo', 55)

    def test_roygbvroygbvroygbv(self):
        self.assert_rearranged_distance('roygbvroygbvroygbv', 103)


if __name__ == '__main__':
    unittest.main()
