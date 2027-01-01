Build note.tex with Tectonic 0.17.0 in its own directory.

    tectonic --untrusted note.tex

The bibliography is in the source. The first build needs access to the
Tectonic package bundle. Alternatively run pdflatex note.tex twice.

Theorem 1 covers all n >= 2k+2 and k >= 1. The linked Lean declaration
establishes the equivalence of conditions 1 and 2. The proof using only
level k with the given independence and chromatic numbers, and the
uniqueness assertion of Corollary 2, are written arguments.

For the separate finite check use Python 3.9 or later, without -O.

    python3 check.py

Each output row gives n, k, the number of triangle-free complements up
to isomorphism and the number satisfying Theorem 1's three equivalent
conditions. Both connected and disconnected graphs are included.

4 1 7 1
5 1 14 1
6 1 38 1
6 2 38 3
7 1 107 1
7 2 107 3
8 1 410 1
8 2 410 3
8 3 410 22

Adding a vertex with an independent neighborhood generates every
triangle-free graph by induction. Minimizing adjacency rows over all
permutations within equal degree and neighbor-degree classes gives
one representative per isomorphism class. The script computes chromatic
numbers by removing independent sets and checks maximality by trying
all one-vertex extensions. Separately it tries all partitions and all
required cross bijections. For positive cases it also recovers the
partition from matching numbers after single vertex deletions and
enumerates all cliques of order n-k to check uniqueness. The level k
test uses the same chromatic numbers as the full sequence test.
Triangle-freeness bounds the independence number of G by two, and
chi(G) = n-k < n ensures that an independent pair exists.
