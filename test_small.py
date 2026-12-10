"""Reference enumeration with no ratio-based pruning."""
from collections import defaultdict
from solve import search

def reference(B):
    found = defaultdict(list)
    def go(lo, n, s, fs):
        if fs and s % n == 0:
            found[s//n].append(tuple(fs))
        for a in range(lo, B//n+1):
            go(a,n*a,s*(a+1),fs+[a])
    go(2,1,1,[])
    return found

for B in (16,80,350,1000):
    ref = reference(B)
    for K in range(2,15):
        assert search(K,B)[0] == sorted(ref[K])
print("fixed-length search agrees with unrestricted brute force on four small caps")
