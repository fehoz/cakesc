# cakesc

Clock page CLK2612252100A, published 2026-12-25 21:00 UTC.

cakesc is one small Python file that works out the scale factor between two round cake tins. It needs Python 3 and nothing else.

## About the numbers

Multiply every ingredient by the factor and watch the baking time. A wider tin at the same depth bakes a little longer.

## Quick start

```sh
python3 cakesc.py 20 23
```

Output:

```
1.32 times the recipe
```

The arguments, in order, are from_cm, to_cm. All of them are plain numbers.

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Import it

```python
>>> from cakesc import calc
>>> calc(20, 23)
'1.32'
```

## Session transcript

The same calls as typed in a terminal:

```console
$ python3 cakesc.py 16 15
0.88 times the recipe
$ python3 cakesc.py 16 20
1.56 times the recipe
$ python3 cakesc.py 16 23
2.07 times the recipe
$ python3 cakesc.py 16 25
2.44 times the recipe
$ python3 cakesc.py 16 30
3.52 times the recipe
$ python3 cakesc.py 18 15
0.69 times the recipe
$ python3 cakesc.py 18 20
1.23 times the recipe
$ python3 cakesc.py 18 23
1.63 times the recipe
$ python3 cakesc.py 18 25
1.93 times the recipe
$ python3 cakesc.py 18 30
2.78 times the recipe
$ python3 cakesc.py 20 15
0.56 times the recipe
$ python3 cakesc.py 20 20
1.0 times the recipe
$ python3 cakesc.py 20 23
1.32 times the recipe
$ python3 cakesc.py 20 25
1.56 times the recipe
$ python3 cakesc.py 20 30
2.25 times the recipe
$ python3 cakesc.py 22 15
0.46 times the recipe
$ python3 cakesc.py 22 20
0.83 times the recipe
$ python3 cakesc.py 22 23
1.09 times the recipe
$ python3 cakesc.py 22 25
1.29 times the recipe
$ python3 cakesc.py 22 30
1.86 times the recipe
$ python3 cakesc.py 24 15
0.39 times the recipe
$ python3 cakesc.py 24 20
0.69 times the recipe
$ python3 cakesc.py 24 23
0.92 times the recipe
$ python3 cakesc.py 24 25
1.09 times the recipe
$ python3 cakesc.py 24 30
1.56 times the recipe
$ python3 cakesc.py 26 15
0.33 times the recipe
$ python3 cakesc.py 26 20
0.59 times the recipe
$ python3 cakesc.py 26 23
0.78 times the recipe
$ python3 cakesc.py 26 25
0.92 times the recipe
$ python3 cakesc.py 26 30
1.33 times the recipe
```

## Source

```python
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
```
## Worked values

Every row below was printed by the script itself.

| from_cm | to_cm | result |
|---|---|---|
| 16 | 15 | 0.88 times the recipe |
| 16 | 20 | 1.56 times the recipe |
| 16 | 23 | 2.07 times the recipe |
| 16 | 25 | 2.44 times the recipe |
| 16 | 30 | 3.52 times the recipe |
| 18 | 15 | 0.69 times the recipe |
| 18 | 20 | 1.23 times the recipe |
| 18 | 23 | 1.63 times the recipe |
| 18 | 25 | 1.93 times the recipe |
| 18 | 30 | 2.78 times the recipe |
| 20 | 15 | 0.56 times the recipe |
| 20 | 20 | 1.0 times the recipe |
| 20 | 23 | 1.32 times the recipe |
| 20 | 25 | 1.56 times the recipe |
| 20 | 30 | 2.25 times the recipe |
| 22 | 15 | 0.46 times the recipe |
| 22 | 20 | 0.83 times the recipe |
| 22 | 23 | 1.09 times the recipe |
| 22 | 25 | 1.29 times the recipe |
| 22 | 30 | 1.86 times the recipe |
| 24 | 15 | 0.39 times the recipe |
| 24 | 20 | 0.69 times the recipe |
| 24 | 23 | 0.92 times the recipe |
| 24 | 25 | 1.09 times the recipe |
| 24 | 30 | 1.56 times the recipe |
| 26 | 15 | 0.33 times the recipe |
| 26 | 20 | 0.59 times the recipe |
| 26 | 23 | 0.78 times the recipe |
| 26 | 25 | 0.92 times the recipe |
| 26 | 30 | 1.33 times the recipe |

