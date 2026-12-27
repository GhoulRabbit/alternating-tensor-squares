"""Integer bounds for the two cuts.  Python 3, no dependencies."""
from math import isqrt


def N(m):
    return m * (m + 1) // 2


def A(m, s):
    return N(m) - N(m - s)


def tests(m, s):
    for j in range(s // 2 + 1):
        if j:
            yield 4 * j, A(m, 2 * j)
        if s % 2:
            yield 4 * j + 1, A(m, 2 * j) + m - s + 1


def verify(m):
    n, t = N(m), (m + 1) // 2
    first = list(tests(m, t))
    for h in range(6, 2*t + 1):
        assert n // h + h - 1 <= N(m-t)
    for d in range(1, isqrt(n) + 1):
        p = (n + d*d + 1) // 2
        for s in range(1, t + 1):
            upper = n if s == t else A(m, s+1) - 1
            if upper < p:
                continue
            lower = max(p, A(m, s))
            for i, v in tests(m, s):
                if i <= d:
                    assert i * lower >= d * v
            threshold = n if 2*s >= m else 2*A(m, s) - s*s
            for r, v in first:
                u = v + r - 1
                if r <= d:
                    assert r * lower > d * u
                    continue
                if lower + r - d > u:
                    continue
                assert min(upper + d*d, u + max(0, 2*d-r)*d) < threshold


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for m in range(12, 256):
        verify(m)
    print('All parameter tests passed for 12 <= m <= 255.')
