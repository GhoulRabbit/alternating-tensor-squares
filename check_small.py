"""Verify the strict principal-hook bound for 3 <= m <= 11.

Run with Python 3.9 or later. No third-party packages are needed.
All arithmetic is integral. Both labels are tested in a width-height tie.
"""
from bisect import bisect_left
from collections import Counter
from math import prod


def characters(m):
    """Murnaghan--Nakayama in reverse, adding shortest hooks first."""
    hooks = range(2*m - 1, 0, -4)
    values = {(): 1}
    for h in reversed(hooks):
        nxt = Counter()
        for lam, value in values.items():
            # Increasing negatives of beta numbers, up to an additive constant.
            b = [i - part for i, part in enumerate(lam + (0,)*h)]
            for j, bead in enumerate(b):
                k = bisect_left(b, bead - h)
                if b[k] == bead - h:
                    continue
                moved = b[:k] + [bead - h] + b[k:j] + b[j+1:]
                mu = tuple(i - x for i, x in enumerate(moved) if i != x)
                nxt[mu] += (-1)**(j-k) * value
        values = {mu: v for mu, v in nxt.items() if v}
    if sum(v*v for v in values.values()) != prod(hooks):
        raise ArithmeticError("column orthogonality failed")
    return values


def tails(lam, m, s):
    """Generate positive parts in the interlacing intervals, without repeats."""
    q = s*s
    extra = sum(lam[:q]) - s*(2*m-s+1)//2
    if extra < 0:
        return
    low = lam[q:] + (0,)*min(q, len(lam))

    def visit(i, cap, left, prefix):
        if left == 0:
            yield prefix + tuple(v for v in low[i:] if v)
        elif i < len(lam):
            high = min(lam[i], cap, low[i] + left)
            for v in range(high, max(low[i], 1) - 1, -1):
                yield from visit(i+1, v, left-v+low[i], prefix+(v,))

    yield from visit(0, lam[0], extra, ())


def check(m):
    values = characters(m)
    counts = [0, 0, 0]
    for lam, v in values.items():
        if len(lam) == 1 or lam[0] < len(lam) or lam == (3, 2, 1):
            continue
        for s in (1, 2):
            for number, eta in enumerate(tails(lam, m, s), 1):
                if number > abs(v):
                    counts[s] += 1
                    break
            else:
                continue
            break
        else:
            raise ArithmeticError((m, lam, v))
    print(m, len(values), max(map(abs, values.values())), *counts[1:])


if __name__ == "__main__":
    print("m support max_abs one_row two_rows")
    for m in range(3, 12):
        check(m)
