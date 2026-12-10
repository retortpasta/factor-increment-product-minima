"""Exact fixed-length enumeration. Usage: python3 solve.py [K]."""
import json
import sys
from pathlib import Path
from math import prod

def search(K, U):
    hits, calls = [], 0
    path = []
    def visit(r, low, n, s):
        nonlocal calls
        calls += 1
        if r == 1:
            delta = K*n-s
            if delta > 0:
                a, rem = divmod(s, delta)
                if rem == 0 and low <= a <= U//n:
                    hits.append(tuple(path + [a]))
            return
        a = low
        while n*a**r <= U and s*(a+1)**r >= K*n*a**r:
            if s*(a+1) < K*n*a:
                path.append(a)
                visit(r-1, a, n*a, s*(a+1))
                path.pop()
            a += 1
    r = 1
    while 2**r <= U:
        if 3**r >= K*2**r:
            visit(r, 2, 1, 1)
        r += 1
    return sorted(hits), calls

if __name__ == "__main__":
    records = json.loads(Path(__file__).with_name("data.json").read_text())
    for key in (sys.argv[1:] or records):
        K, U = int(key), records[key]["bound"]
        hits, calls = search(K, U)
        want = sorted(tuple(f) for f in records[key]["factorizations"])
        if hits != want or not hits:
            raise RuntimeError((K, hits, want))
        for f in hits:
            if prod(f) != U or prod(x+1 for x in f) != K*U:
                raise RuntimeError(("witness failed", K, f))
        print(f"{K}: minimum {U}; {len(hits)} multiset(s); {calls} nodes")
