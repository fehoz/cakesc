#!/usr/bin/env python3
"""cakesc: scale factor between two round cake tins."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: from_cm, to_cm."""
    return round((b/a)**2,2)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: cakesc.py from_cm to_cm")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "times the recipe")
