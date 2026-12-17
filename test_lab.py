import math
import unittest
from lab import lab06


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter06(unittest.TestCase):
    def test_experiment(self):
        r = lab06(None)
        same(r['Fisher']['gap_change'], 1/math.sqrt(257))
        same(r['DiM']['accuracy'], .75)


if __name__ == "__main__":
    unittest.main()
