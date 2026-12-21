# A split DRAT certificate for Erdős #1158 at n = 9

For the 3-uniform hypergraph whose forbidden subhypergraph is K(2,2,2), the exact finite extremal number on 9 vertices is 54. This does not address the asymptotic question in Erdős #1158.

The size-54 witness is from Danzper's partial result ([source and results](https://github.com/Danzper/erdos-partial-results/tree/main/erdos-1158), commit `1275b97ba4ffbd50d3f9cb8341d4fc5a7ed5978b`; [review](https://erdosproblemaday.com/submission/46gnr4)). Its literal-definition checker and the upper-bound certificate code here were written separately. The published review had checked the author's enumeration but did not report a checked DRAT certificate.

## What is certified

`finite.py` labels one variable per triple of `[n]`. Each 6-subset has 15 matchings into three pairs. For each matching, a clause excludes the simultaneous presence of its eight transversal triples. A sequential counter on the absent triples enforces the cardinality threshold. `n9-ge55.cnf` is the direct formula; the supplied DRAT proofs are for **reduced leaves**, not for that single file.

Any solution with at least 55 triples contains one with exactly 55. With 55 triples some vertex has degree at most `floor(3*55/9)=18`, so its deletion leaves a free 8-point base with at least 37 triples. `bases.cpp` regenerates all such bases up to isomorphism: 5,310 with 37 triples and 24 with 38. It also counts zero with 39 or more, so every vertex of a hypothetical 55-edge solution has degree at least `55-38=17`.

For completeness of the base list, delete a minimum-degree vertex from an 8-point family with `m >= 37`: at least `m-floor(3m/8) >= 24` triples remain on seven vertices. The code exhausts these seven-point families by writing absent triples as a hitting set of the forbidden blocks. At each step, choose any unhit block and partition by its first absent triple among the still-available choices. This gives disjoint branches covering all ways to hit that block. If all blocks are hit, choose any remaining absent triples needed to reach the exact count. If a block has no possible absent triple or there are too few choices left, the branch is impossible. It then groups the actual labelled results under all 7! permutations. For each representative it exhausts the 21 triples incident to a new vertex using the very same partition rule, keeps every extension where that vertex can be minimum degree, and quotients the results by vertex permutations. The last canonicalization orders vertices by their degree and histogram of pair codegrees and exhausts all permutations within ties. Both signatures are isomorphism invariants and all tie orderings are considered. A canonical mask uses the bit order of `itertools.combinations(range(1,9),3)`.

For base row `i` (zero-based) in `bases8.mask`, `leaves.py` substitutes the 56 fixed base triples into the forbidden clauses, retains one variable for each of the 28 remaining triples, requires exactly enough new triples to make 55, and adds the necessary lower bound of 17 on every vertex degree. The supplied proof is `proof9/NNNN.drat.gz`, where `NNNN` is `i` zero-padded to four digits. Every such leaf was checked with `drat-trim`. The certificate combines the base-list coverage argument with these 5,334 DRAT refutations. The witness checker recomputes forbidden copies from the definition, checks vertex labels, rejects repeated triples, and verifies the count is exactly 54.

## Replay

Needs Bash, Python >= 3.10, a C++17 compiler, and `drat-trim`. Solver regeneration additionally needs Kissat. Tool versions used:

- `drat-trim`: [marijnheule/drat-trim](https://github.com/marijnheule/drat-trim), commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`.
- `kissat`: [arminbiere/kissat](https://github.com/arminbiere/kissat), version 4.0.5, commit `33c079a734580d31b0b11ed1552e7579b00ffe95`.

Extract the code ZIP and both proof volume ZIPs into the same directory without flattening paths. Then, from that directory:

```sh
sha256sum -c SHA256SUMS
DRAT_TRIM=/path/to/drat-trim bash verify9.sh
```

`verify9.sh` rebuilds the forbidden blocks for seven and eight points and the raw `n9-ge55.cnf`, compares the freshly enumerated base list byte-for-byte, verifies the witness, and regenerates each leaf DIMACS before checking its proof. It fails on a missing proof, an invalid proof or a different base list. Use `JOBS=4` to parallelize the proof checks on four cores. The leaf DIMACS need not be saved as part of the download.

To generate fresh proofs instead of replaying the supplied ones:

```sh
python3 leaves.py make 9 bases8.mask fresh-proof9 --kissat /path/to/kissat \
  --drat-trim /path/to/drat-trim --jobs 2
python3 leaves.py verify 9 bases8.mask fresh-proof9 --drat-trim /path/to/drat-trim
```

A separate section or release, if present, handles any later n=10 result. The archive described above claims only n=9.
