# Erdős Problem #1158: finite order 11

**Author:** nicogarrr · **Date:** 21 December 2026

Let `ex₃(n)` be the largest number of edges of a 3-uniform hypergraph on `n` vertices with no copy of `K(2,2,2)`. This package gives an explicit certificate that **96 ≤ ex₃(11) ≤ 101**. The lower bound is unconditional. The upper bound uses the separately certified order-10 upper bound of 74. Neither an exact value at order 11 nor a new asymptotic result is claimed.

## Current comparison

[Our exact order-10 certificate](../exact-73/) lowers this package's original ceiling from 101 to 100 by the same deletion count. The 96-triple witness is unchanged. [Danzper's updated computation](https://github.com/Danzper/erdos-partial-results/commit/5498ad2cf7e0c7a6cd16f189987a4b67e65ec291) already gives 95–100; our witness improves only the lower endpoint of that interval. Their earlier tracker entry, cited below, still gives 95–105. No priority claim is made.

## The two bounds in the original package

- `n11_96.json` lists 96 distinct triples of `{1,...,11}`. The first checker enumerates each of the 6,930 partitions of a six-set into three unordered pairs and checks that its eight crossing triples are never all present. The second builds the common link graph for each of the 55 unordered vertex pairs. A copy of `K(2,2,2)` with that pair as a part exists exactly when the common link graph contains a `C₄`: its two opposite vertices are the second pair and the other opposite vertices are the third pair. The second checker excludes every such cycle by checking the common-neighbour counts of all 1,980 opposite-pair candidates across the link graphs.
- If an 11-vertex example has `m` triples, their total number over its 11 induced 10-vertex subgraphs is `8m`: each triple survives exactly eight choices of the deleted vertex. Each subgraph has at most 74 triples by the [order-10 certificate](https://github.com/nicogarrr/erdos-1158-ex3/commit/f9088f0b33373fc6b99d2e5ee153d112e427afd8). Thus `8m ≤ 11 × 74 = 814`, so `m ≤ 101`.

The 96-triple witness has degree multiset `(25², 26⁵, 27⁴)` and its densest induced subgraphs on 10 and 9 vertices have 71 and 51 triples, respectively. The archive also preserves both 95-triple witnesses: one keeps the fixed 73-triple witness at order 10, and one was found by search and deleting a triple from the unique octahedron of a 96-triple candidate. The upper bound on extensions of the fixed 73-triple instance is not part of this package.

## Replay

Requires Python 3.8+ and `sha256sum`. No search, SAT solver or network access is needed for the lower-bound replay.

```sh
bash verify.sh
```

`receipts.txt` records the two checkers' outputs for each witness. The SHA-256 of `n11_96.json` is `b4b7fc94475b8bcf7e13d1cb8c34be075842b4f43b044a5f79a4db9f7fdfa796`.

Optional heuristic rediscovery, using a C++17 compiler:

```sh
c++ -std=c++17 -O3 search.cpp -o search
./search 8675609 96 120 found.txt sa_seed_96one.txt
```

The seed file is **not** a witness; it contains one octahedron. On the recorded run the search found a zero-conflict family after 31,374,502 attempted swaps. The 120-second argument is just a run limit. A timeout is not evidence of nonexistence. The checkers, not the search output, certify the construction.

## Public-source check and limits on priority

[Danzper's earlier tracker entry](https://erdosproblemaday.com/submission/46gnr4) gives 95–105. Their newer repository version linked above gives 95–100. This source check is not a claim of first discovery. In particular, a result on 11 vertices **in each part**, a graph rather than a 3-graph, or an asymptotic exponent does not settle this finite instance.

| Source inspected | Scope and finding |
|---|---|
| [Bloom, Erdős Problems #1158](https://www.erdosproblems.com/1158) and [history](https://www.erdosproblems.com/history/1158) | States the asymptotic problem; no order-11 entry. |
| [Erdős, On extremal problems of graphs and generalized graphs (1964)](https://www.renyi.hu/~p_erdos/1964-13.pdf) | Foundational bound; does not give the unrestricted 11-vertex tabulation. |
| [Keevash, Hypergraph Turán Problems](https://people.maths.ox.ac.uk/keevash/papers/turan-survey.pdf) | Survey of 3-graph Turán problems, not a source for this finite number. |
| [3-uniform Turan hypergraphs](http://abel.math.umu.se/~klasm/Data/hypergraphs/turan3.html) | Gives small values for other forbidden hypergraphs, not `K(2,2,2)`. |
| [MathOverflow query about this forbidden family](https://mathoverflow.net/questions/430724/bounds-for-mathrmexn-k-2-dots-2r) | Discusses asymptotic bounds; no order-11 certificate. |
| [Gordeev (2023)](https://arxiv.org/abs/2307.04447) | Asymptotic lower-bound construction; no matching order-11 entry. |
| [Menezes, revised preprint](https://arxiv.org/html/2609.22381v2) | Asymptotic tripartite result with part sizes `q⁴`, not an 11-vertex unrestricted tabulation. |
| [Cairn Commons, #1158](https://cairn-commons.com/problems/erdos-1158) | Tracks the general conjecture; no order-11 entry. |
| [Existing finite-order project](https://github.com/nicogarrr/erdos-1158-ex3) | Provided the order-9 and order-10 context. The cited pinned commit covers the order-10 upper bound used above. |
