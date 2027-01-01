"""Finite check of Theorem 1 by vertex extension, Python 3.9+."""
from itertools import combinations, permutations, product
from functools import lru_cache

def verts(s):
    while s:
        b = s & -s
        yield b.bit_length()-1
        s -= b

def canonical(h):
    # Sort by degree and multiset of neighbor degrees, then try all ties.
    d = [bin(v).count("1") for v in h]
    groups = {}
    for i, row in enumerate(h):
        key = d[i], tuple(sorted(d[j] for j in verts(row)))
        groups.setdefault(key, []).append(i)
    orders = product(*(permutations(groups[k]) for k in sorted(groups)))
    def rows(order):
        return tuple(sum(1 << j for j, u in enumerate(order) if h[v] >> u & 1)
                     for v in order)
    return min(rows(sum(o, ())) for o in orders)

def extend(graphs, n):
    out = set()
    for h in graphs:
        for s in range(1 << (n-1)):
            if not any(h[i] & s for i in verts(s)):
                rows = tuple(x | ((s >> i & 1) << (n-1)) for i, x in enumerate(h))
                out.add(canonical(rows + (s,)))
    return out

def test(h, k):
    n = len(h)
    full = (1 << n)-1
    g = [full ^ (1 << v) ^ row for v, row in enumerate(h)]
    sets = range(1 << n)
    independent = [s for s in sets if s and not any(g[i] & s for i in verts(s))]
    chi = [0]
    for s in range(1, full+1):
        chi.append(1 + min(chi[s ^ i] for i in independent if i & s == i))
    profile = chi[full] == n-k and all(
        bin(s).count("1") == min(2*j, j+k)
        for j in range(1, n-k+1) for s in sets
        if chi[s] <= j and all(chi[s | (1 << v)] > j for v in verts(full ^ s)))
    def works(a):
        b = [v for v in range(n) if v not in a]
        return (all(not (h[i] >> j & 1) for i,j in combinations(b, 2))
                and all(any(all(h[i] >> j & 1 for i,j in zip(a, p))
                            for p in permutations(y)) for y in combinations(b, k)))
    parts = [a for a in combinations(range(n), k) if works(a)]
    single = chi[full] == n-k and all(
        bin(s).count("1") == 2*k for s in sets if chi[s] <= k and
        all(chi[s | (1 << v)] > k for v in verts(full ^ s)))
    assert profile == bool(parts) == single, (h, k)
    if profile:
        @lru_cache(None)
        def nu(s):
            if not s:
                return 0
            v = next(verts(s))
            t = s ^ (1 << v)
            return max([nu(t)] + [1+nu(t ^ (1 << w)) for w in verts(h[v] & t)])
        fixed = tuple(v for v in range(n) if nu(full ^ (1 << v)) < nu(full))
        assert parts == [fixed], (h, k)
        cliques = [s for s in sets if bin(s).count("1") == n-k and
                   not any(h[v] & s for v in verts(s))]
        assert cliques == [full ^ sum(1 << v for v in fixed)]
    return profile

graphs = {()}
for n in range(1, 9):
    graphs = extend(graphs, n)
    for k in range(1, n//2):
        print(n, k, len(graphs), sum(test(h, k) for h in graphs))
