"""06 · A perfect probe with no steering effect"""
import json
import math
from itertools import product
from statistics import mean


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def unit(v):
    length = math.sqrt(dot(v, v))
    if length <= 1e-12:
        raise ValueError("A direction needs nonzero length")
    return [x/length for x in v]


def lab06(rng):
    """Compare readout accuracy and causal effects for four unit steps."""
    offsets = list(product((-2, 2), (-.5, .5)))
    data = [([s+a, s+b], s) for a, b in offsets for s in (1, -1)]
    results = {}
    for key, w in dict(x=[1, 0], y=[0, 1], DiM=[2, 2], Fisher=[.5, 8]).items():
        r = unit(w)
        results[key] = dict(accuracy=mean(y*dot(h, r) > 0 for h, y in data),
                            # TODO gap_change · See README.md for the exercise.
                            gap_change=todo("gap_change"))
    return results


if __name__ == "__main__":
    result = lab06(None)
    print(json.dumps(result, indent=2, allow_nan=False))
