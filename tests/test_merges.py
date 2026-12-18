import unittest
from src.tracker import track


class MergeTests(unittest.TestCase):

    def test_merge_two_lines(self):
        old = ["int a = 1;", "int b = 2;"]
        new = ["int a = 1; int b = 2;"]

        rows = track(old, new)

        for i in (1, 2):
            self.assertTrue(any(
                r["old"] == i
                and r["new"] == [1]
                and r["type"] == "merged"
                for r in rows
            ))

    def test_merge_three_lines(self):
        old = ["a = 1;", "b = 2;", "c = 3;"]
        new = ["a = 1; b = 2; c = 3;"]

        rows = track(old, new)

        for i in (1, 2, 3):
            self.assertTrue(any(
                r["old"] == i
                and r["new"] == [1]
                and r["type"] == "merged"
                for r in rows
            ))

    def test_unrelated_lines_not_merged(self):
        old = ["int a = 1;", "int b = 2;"]
        new = ["return false;"]

        rows = track(old, new)

        self.assertFalse(any(
            r["type"] == "merged" for r in rows
        ))


if __name__ == "__main__":
    unittest.main()