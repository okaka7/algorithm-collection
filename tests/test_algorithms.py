import unittest

from exercises import (
    binary_search,
    euclidean_algorithm,
    factorial,
    first_unique,
    linear_search,
    max_subarray,
    merge_intervals,
    min_coins,
    prime_number,
    shortest_grid_path,
    valid_brackets,
)


class TestAlgorithms(unittest.TestCase):
    def test_linear_search(self):
        for values, target, expected in [
            ([8, 3, 3, 1], 3, 1),
            ([8, 3, 1], 2, -1),
            ([], 2, -1),
            ([2], 2, 0),
        ]:
            with self.subTest(values=values, target=target):
                self.assertEqual(linear_search.solve(values, target), expected)

    def test_factorial(self):
        for n, expected in [(0, 1), (1, 1), (5, 120), (10, 3628800)]:
            with self.subTest(n=n):
                self.assertEqual(factorial.solve(n), expected)

    def test_factorial_negative(self):
        with self.assertRaises(ValueError):
            factorial.solve(-1)

    def test_euclidean_algorithm(self):
        for a, b, expected in [
            (48, 18, 6),
            (18, 48, 6),
            (17, 13, 1),
            (7, 7, 7),
            (-48, 18, 6),
            (48, -18, 6),
            (-48, -18, 6),
            (0, -9, 9),
            (-9, 0, 9),
            (0, 0, 0),
        ]:
            with self.subTest(a=a, b=b):
                self.assertEqual(euclidean_algorithm.solve(a, b), expected)

    def test_prime_number(self):
        for n, expected in [
            (-7, False),
            (0, False),
            (1, False),
            (2, True),
            (3, True),
            (4, False),
            (9, False),
            (21, False),
            (49, False),
            (97, True),
        ]:
            with self.subTest(n=n):
                self.assertIs(prime_number.solve(n), expected)

    def test_binary_search(self):
        for values, target, expected in [
            ([-5, -2, 0, 4, 9], 4, 3),
            ([1, 2, 2, 2, 7], 2, 1),
            ([3, 3, 3], 3, 0),
            ([1, 4], 2, -1),
            ([1, 4], 9, -1),
            ([1, 4], 0, -1),
            ([4], 4, 0),
            ([], 4, -1),
        ]:
            with self.subTest(values=values, target=target):
                self.assertEqual(binary_search.solve(values, target), expected)

    def test_first_unique(self):
        for text, expected in [
            ("swiss", 1),
            ("aabbc", 4),
            ("aabb", -1),
            ("", -1),
            ("aA", 0),
            ("あいあう", 1),
        ]:
            with self.subTest(text=text):
                self.assertEqual(first_unique.solve(text), expected)

    def test_valid_brackets(self):
        for text, expected in [
            ("", True),
            ("{[()]}", True),
            ("()[]{}", True),
            ("([)]", False),
            (")(", False),
            ("((", False),
            ("[)", False),
        ]:
            with self.subTest(text=text):
                self.assertIs(valid_brackets.solve(text), expected)

    def test_merge_intervals(self):
        for intervals, expected in [
            ([(8, 10), (1, 3), (2, 6)], [(1, 6), (8, 10)]),
            ([(1, 4), (4, 5), (5, 6)], [(1, 6)]),
            ([(1, 9), (2, 4), (1, 9)], [(1, 9)]),
            ([(2, 2), (-3, 1)], [(-3, 1), (2, 2)]),
            ([], []),
        ]:
            with self.subTest(intervals=intervals):
                original = intervals.copy()
                self.assertEqual(merge_intervals.solve(intervals), expected)
                self.assertEqual(intervals, original)

    def test_max_subarray(self):
        for values, expected in [
            ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
            ([-8, -3, -5], -3),
            ([5], 5),
            ([1, 2, 3], 6),
            ([0, -1, 0], 0),
        ]:
            with self.subTest(values=values):
                self.assertEqual(max_subarray.solve(values), expected)

    def test_shortest_grid_path(self):
        for grid, expected in [
            ([[0, 1, 0], [0, 0, 0]], 3),
            ([
                [0, 0, 0, 0, 0],
                [1, 1, 1, 1, 0],
                [0, 0, 0, 0, 0],
                [1, 1, 0, 1, 1],
                [0, 0, 0, 0, 0],
            ], 12),
            ([[0, 1], [1, 0]], -1),
            ([[0]], 0),
            ([[1]], -1),
            ([[1, 0]], -1),
            ([[0], [1]], -1),
        ]:
            with self.subTest(grid=grid):
                self.assertEqual(shortest_grid_path.solve(grid), expected)

    def test_min_coins(self):
        for coins, amount, expected in [
            ([1, 2, 5], 11, 3),
            ([1, 3, 4], 6, 2),
            ([2], 3, -1),
            ([7], 21, 3),
            ([], 1, -1),
            ([], 0, 0),
        ]:
            with self.subTest(coins=coins, amount=amount):
                self.assertEqual(min_coins.solve(coins, amount), expected)


if __name__ == "__main__":
    unittest.main()
