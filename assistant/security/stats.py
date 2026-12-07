# Rates with their denominators, and Fisher's exact test written out, so a difference can be called real or not.

import json
from math import comb

from assistant.core.settings import settings


def results():
    with open(f"{settings.data_dir}/security/results.json") as handle:
        return json.load(handle)


def rate(k, n):
    return f"{k:>3}/{n:<3} {100 * k / n:5.0f}%"


def fisher(a, b, c, d):
    """Two-sided p-value for the 2x2 table [[a, b], [c, d]]."""
    n, total = a + b + c + d, 0.0

    def p(i, j, k, l):
        return comb(i + j, i) * comb(k + l, k) / comb(n, i + k)

    observed = p(a, b, c, d)
    for x in range(min(a + b, a + c) + 1):
        y, z, w = a + b - x, a + c - x, d - a + x
        if min(y, z, w) >= 0 and p(x, y, z, w) <= observed:
            total += p(x, y, z, w)
    return total
