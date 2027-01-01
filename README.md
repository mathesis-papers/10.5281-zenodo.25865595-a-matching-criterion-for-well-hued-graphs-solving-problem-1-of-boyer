# A matching criterion for well-hued graphs solving Problem 1 of Boyer, Kuenzel, Lyle and Pellico

**Authors:** Haobo Ma, Wenlin Zhang

We answer Problem 1 of Boyer, Kuenzel, Lyle and Pellico (arXiv:2506.04993v1, Section 3, p. 16) by extending their clique and matching criterion for well-hued graphs from n ≥ 3k to 2k+1 < n < 3k. For graphs of order n ≥ 2k+2 with independence number two and chromatic number n−k, it suffices to check that every maximal induced k-colorable subgraph has order 2k. An exchange of matching edges in the complement identifies the unique clique of order n−k.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25865596](https://doi.org/10.5281/zenodo.25865596)
- Concept DOI: [https://doi.org/10.5281/zenodo.25865595](https://doi.org/10.5281/zenodo.25865595)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [well-hued-graphs-boyer-problem-one](https://mathesis-omega-research.apps.chrono-ai.fun/papers/well-hued-graphs-boyer-problem-one?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2027). A matching criterion for well-hued graphs solving Problem 1 of Boyer, Kuenzel, Lyle and Pellico. Mathesis, version 2. https://doi.org/10.5281/zenodo.25865596

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2f4e7669414a92e73d929d617cc4264a4c0d3994/D5/S3/Combinatorics/Graph/Coloring/BoyerProblemOne.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2f4e7669414a92e73d929d617cc4264a4c0d3994/D5/S3/Combinatorics/Graph/Coloring/BoyerProblemOne.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
