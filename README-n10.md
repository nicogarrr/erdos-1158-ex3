# Erdős #1158, n = 10: a checked upper bound of 76

For the maximum number of triples on ten vertices with no K(2,2,2), this certificate improves both ends of the 72 to 77 interval in Danzper's partial result. The new 73-triple witness is supplied as `n10_73.json`; the 72-triple witness retained as the starting seed is from [that submission's repository](https://github.com/Danzper/erdos-partial-results/tree/main/erdos-1158), commit `1275b97ba4ffbd50d3f9cb8341d4fc5a7ed5978b`. Thus the checked finite bounds are **73 <= ex_3(10,K(2,2,2)) <= 76**. This does not settle the exact ten-vertex value or the asymptotic Erdős problem.

## Exhaustive reduction

1. Suppose a free family with 77 or more triples exists. Retain exactly 77. As the n=9 certificate proves, deleting any vertex leaves at most 54 triples. Each vertex therefore has degree at least 23. The sum of degrees is 231, so nine vertices have degree 23 and one has degree 24.
2. For an unordered pair of vertices, its codegree counts triples containing both. The sum of codegrees over all pairs is `3*77=231`. Pairs incident to the vertex of degree 24 contribute `2*24=48`, leaving 183 across the 36 pairs of degree-23 vertices. Some such pair has codegree at least 6.
3. Label those endpoints 9 and 10. Deleting both leaves `77-23-23+codegree(9,10) >= 37` triples on eight vertices. The n=9 certificate's exhaustive 8-point enumeration proved that the base has either 37 or 38 triples and is isomorphic to one of the 5,334 canonical bases in `bases8.mask`. Relabel only vertices 1 to 8 according to that isomorphism.
4. Deleting vertex 10 alone leaves 54 triples on nine vertices. The minimum degree remaining is at least `23-8=15`, since any pair on ten vertices is in at most eight triples. For each base, the projection formula seeks all K(2,2,2)-free 54-triple intermediates extending the base by vertex 9 and satisfying this minimum degree. The four rows of `candidates.tsv` contain the only possibilities: each row is `base index (zero-based), incident-triple mask`, written as two whitespace-separated base-10 integers. The mask bits follow the lexicographic order on the 28 triples incident with vertex 9. The verifier checks each listed intermediate against the definition, blocks precisely its projected assignment, then checks a DRAT refutation of the resulting formula for each of the 5,334 bases. The completeness of the candidate list does not rely on trusting the SAT model enumeration that originally found it.
5. For each of the four rows, the extension formula fixes all triples on vertices 1 to 9. It seeks 23 triples incident to vertex 10, excludes every forbidden copy, and imposes exactly degree 23 for vertex 9 and degrees 23 to 24 for vertices 1 through 8. All four formulas have checked DRAT refutations. This contradicts the hypothetical 77-edge family.

There are two proof sets: `proof10-project/NNNN.drat.gz` (one for each base row, including the four bases with a known projected assignment) and `proof10-extend/NNNN.drat.gz` (one for each candidate row). The underlying DRAT is in binary format. `phase10.py` deterministically regenerates each DIMACS instance. The argument is a split certificate, not a monolithic DRAT proof for the direct 77-triple CNF.

## The 73-triple witness

`finite.py check 10 73 n10_73.json` checks the literal pair-transversal definition. `check_links.py 10 73 n10_73.json` separately tests that for every vertex pair, the intersection of their link graphs has no 4-cycle: two opposite vertices of a 4-cycle would have at least two common neighbors. A 4-cycle in this intersection is exactly a K(2,2,2) whose first pair is the pair defining the two links. Both checks ran successfully. A fixed-cardinality heuristic starting from the 72-edge witness found the new witness, using seed `977201641` for the supplied `hunt.cpp` and reaching zero forbidden blocks at iteration `20021162` in the run built with GCC 11.4.0. `bash replay_hunt73.sh <output-path>` reruns that search and checks its output. The heuristic is not part of the proof of the upper bound, and verifying the supplied witness does not require replaying the randomized search.

## Replay

Extract the n=9 code and the n=10 code and proof volume ZIPs into the same directory without flattening paths. Keep the n=9 proof volumes as well if replaying its upper bound from scratch. Start with the n=9 instructions in `README.md`, then:

```sh
sha256sum -c SHA256SUMS-n10
DRAT_TRIM=/path/to/drat-trim bash verify10.sh
```

The checker uses the same pinned `drat-trim` as n=9. Witness verification and clause generation depend only on Python 3.10+ and its standard library. `JOBS=4` is optional. To generate new proofs instead, use `python3 phase10.py make project bases8.mask candidates.tsv new-project --kissat /path/to/kissat --drat-trim /path/to/drat-trim`, and repeat with `extend` and a different output directory. To replay n=10, you must accept the n=9 result and its certified base enumeration, or replay `verify9.sh` first.
