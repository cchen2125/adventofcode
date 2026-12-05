import unittest

from puzzle4 import count_instructions, fewest_instructions


class FewestInstructionsTests(unittest.TestCase):
    def test_repeating_rgb_pattern(self):
        self.assertEqual(fewest_instructions("rgbrgbrgbr"), 3)

    def test_partially_illegible_barcode_o_v_y(self):
        self.assertEqual(fewest_instructions("o??v???y"), 5)

    def test_partially_illegible_barcode_b_g(self):
        self.assertEqual(fewest_instructions("??bg?v??"), 4)

    def test_instruction_pattern_question_v_r(self):
        self.assertEqual(fewest_instructions("?vr"), 2)

    def test_one_known_character(self):
        self.assertEqual(fewest_instructions("??b?????"), 1)

    def test_fully_illegible_barcode(self):
        self.assertEqual(fewest_instructions("???"), 1)

    def test_count_instructions_for_multiple_barcodes(self):
        barcodes = [
            "rgbrgbrgbr",
            "?rv",
            "o??v???y",
            "??bg?v??",
            "??b?????",
            "???",
        ]
        self.assertEqual(count_instructions(barcodes), 16)
        barcodes2 = [
            "b??????abcd?b?da?c??????b"
        ]
        self.assertEqual(count_instructions(barcodes2), 4)  


if __name__ == "__main__":
    unittest.main()
