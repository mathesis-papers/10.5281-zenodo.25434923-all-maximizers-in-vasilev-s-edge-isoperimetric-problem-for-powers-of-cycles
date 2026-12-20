"""Exact checks for powers of cycles. Run with python3 check.py."""
from itertools import combinations
from math import comb


def check(n):
    vertices = frozenset(range(n))
    intervals = [{frozenset((a+j) % n for j in range(k)) for a in vertices}
                 for k in range(n+1)]
    pairs = {(x, y): min(y-x, n-y+x) for x, y in combinations(range(n), 2)}
    cases = cube = 0
    for k in range(n+1):
        r = min(k, n-k)
        maxima = [-1]*n
        seconds = [-1]*n
        for subset in combinations(range(n), k):
            u = frozenset(subset)
            small = u if k == r else vertices-u
            diam = max((pairs[x, y] for x, y in combinations(sorted(small), 2)), default=0)
            hist = [0]*n
            for pair in combinations(subset, 2):
                hist[pairs[pair]] += 1
            interval = u in intervals[k]
            e = 0
            for s in range(1, n):
                e += hist[s]
                cases += 1
                if n <= 2*s+1:
                    top = comb(k, 2)
                    optimal = True
                elif r <= s+1:
                    top = comb(r, 2)+s*(k-r)
                    optimal = diam <= s
                else:
                    top = s*k-comb(s+1, 2)
                    optimal = interval
                assert e <= top and (e == top) == optimal, (n, k, s, u)
                maxima[s] = max(maxima[s], e)
                if interval:
                    assert optimal
                else:
                    seconds[s] = max(seconds[s], e)
                if n >= 2*s+3 and r >= s+1:
                    assert (e == top) == interval
                if n == 2*s+2 and r == s+1:
                    assert optimal == all((i in u) != (i+s+1 in u) for i in range(r))
                if s == 3 and r >= 4:
                    starts = [i for i in range(n) if (i in u) != ((i-1) % n in u)]
                    runs = [(j-i) % n for i, j in zip(starts, starts[1:]+starts[:1])]
                    t = sum(a >= 3 for a in runs)
                    l = sum(min(a, runs[i-1]) >= 2 for i, a in enumerate(runs))
                    assert e + len(starts) + t + l == 3*k
                    cube += 1
        for s in range(1, n):
            if n >= 2*s+3 and r >= s+1:
                witness = frozenset(range(k-1)) | {k}
                assert witness not in intervals[k]
                assert sum(d <= s for (x,y), d in pairs.items() if x in witness and y in witness) == seconds[s]
                assert maxima[s] == seconds[s]+1 == s*k-comb(s+1, 2)
    return cases, cube


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    totals = list(map(check, range(3, 17)))
    print("All powers, 3 <= n <= 16:", sum(x for x, y in totals), "subset-power pairs")
    print("Cube identity, 4 <= k <= n-4:", sum(y for x, y in totals), "subsets")
