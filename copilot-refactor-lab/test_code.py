import unittest

from main import bubble_sort, sum_of_squares


class TestMain(unittest.TestCase):
    def test_bubble_sort_sorts_in_place_and_returns_the_list(self):
        cases = [
            ([3, 1, 2, 1], [1, 1, 2, 3]),
            ([], []),
            ([5], [5]),
            ([1, 2, 3], [1, 2, 3]),
            ([3, 2, 1], [1, 2, 3]),
        ]
        for values, expected in cases:
            with self.subTest(values=values):
                result = bubble_sort(values)

                self.assertEqual(values, expected)
                self.assertIs(result, values)

    def test_sum_of_squares(self):
        cases = [
            ([1, 2, 3], 14),
            ([-2, 3], 13),
            ([], 0),
            ([0], 0),
        ]
        for numbers, expected in cases:
            with self.subTest(numbers=numbers):
                self.assertEqual(sum_of_squares(numbers), expected)