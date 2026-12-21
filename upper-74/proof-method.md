# Erdős problem #1158, order ten: refutation at 75 triples

A 10-vertex 3-uniform hypergraph with no complete tripartite hypergraph `K(2,2,2)` has at most **74 triples**. The 73-triple witness gives **73 ≤ ex₃(10) ≤ 74**. This certificate does not decide whether a 74-triple example exists or resolve the asymptotic problem.

## Coverage argument

Take an exact 75-triple subfamily of any hypothetical free family with at least 75 triples. The certified bound `ex₃(9)=54` implies every vertex has degree at least 21. The average degree is 22.5, so the minimum is 21 or 22.

- **A vertex of degree 21 exists.** Deleting a degree-21 vertex gives a 54-triple projection. The previous certificate for the order-ten refutation at 76 triples proves that every free 54-triple projection, after deleting a minimum-degree vertex and canonically labeling the eight remaining vertices, occurs in the five-row table `candidates76.tsv`. For each row we check a DRAT refutation of the extension formula requiring exactly 21 new triples and old-vertex degrees at least 21. Therefore this case is impossible.
- **All degrees are at least 22.** Remove a vertex of minimum degree 22 to get a free 53-triple projection on nine vertices. Removing a minimum-degree vertex of that projection (of degree at most `floor(3·53/9)=17`) leaves at least 36 triples on eight vertices. The included `bases.cpp` exhaustively regenerates the same 301,355 bases as in the previous certificate. The nine-point projection formula for each base of size `m` requires exactly `d=53−m` new triples, excludes every forbidden block, and requires degree at least `d` at each of the other eight vertices. The upper bound `159−8d` on every degree follows because the sum of degrees is 159 and the eight other vertices each have degree at least `d`.

The table `candidates75-m53.tsv` lists 25,367 projected assignments in the format `(zero-based eight-point base row, 28-bit incident-triple mask in lexicographic order)`. Blocking clauses negate the chosen positives of each listed projection; the total cardinality is fixed. For each of 589 disjoint batches of consecutive rows, `project75.cpp` rebuilds a DIMACS formula. Each row has private variables and one selector, all its clauses are guarded by the negative selector, and the batch requires at least one selector. Refuting a batch refutes every blocked row in it. Therefore no additional projected assignment exists.

`canon9.cpp` exhaustively deduplicates the projected assignments under arbitrary nine-vertex relabeling. It orders vertices by degree and the histogram of pair codegrees, then minimizes the edge bitmap over permutations within ties. It keeps the least base row and mask in each class. Replay regenerates the 11,726 representatives in `candidates75-m53-canon.tsv`. Each extension formula fixes the 53 old triples, excludes all forbidden copies, requires exactly 22 fresh triples and requires final degree at least 22 at every old vertex. Every representative has a checked DRAT refutation. The encoder used on rows `[1000,5000)` differs from that for other extension rows but implements the same conditions; replay uses the matching encoder for each file.

## Projection proof format

Each `.tree.xz` contains an XZ-compressed preorder forest with one binary decision tree per row of a batch. Zero is a leaf. A byte in 1–28 gives the fresh triple variable to split on, with the absent child first and the present child second. The unpacker does no search. It emits a binary DRAT clause at every node, in postorder: the negative selector disjoined with the negations of the decisions leading to that node. At an internal node, the child clauses establish the parent's reverse unit propagation (RUP) check. The checker independently validates the leaf clauses it uses, each relevant negative selector, and the final contradiction with the at-least-one-selector clause. It uses `drat-trim -U` to allow only RUP additions. Extension proofs are ordinary binary DRAT compressed with gzip.

To materialize a projection batch, uncompress its tree to `0-512.tree` in a temporary directory, compile `project75.cpp` with `c++ -O3 -std=c++17`, and generate `blocks9.txt` with `python3 finite.py blocks 9`. Then run:

```sh
./project75 blocks9.txt bases8-ge36.mask candidates75-m53.tsv 0 512 512 /path/to/tmp unpack
drat-trim /path/to/tmp/0-512.cnf /path/to/tmp/0-512.drat -U
```

## Full replay

Verify the archive SHA-256 manifest, extract the code ZIP and all proof ZIPs into the same directory retaining paths, and run:

```sh
sha256sum -c SHA256SUMS-n10-ge75-archives
DRAT_TRIM=/path/to/drat-trim JOBS=2 bash verify75.sh
```

Replay requires Bash, a C++17 compiler, Python 3.10+ with `lzma`, and [drat-trim](https://github.com/marijnheule/drat-trim) (checked at commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`). It verifies 301,355 projection rows in 589 batches, 5 extensions of 54-triple projections, and 11,726 extensions of 53-triple projections. Also replay the earlier certificates for `ex₃(9)=54` and for the completeness of the five-row `candidates76.tsv` table in the 76-triple refutation. The copies of `candidates76.tsv` in the two packages must agree byte for byte. Replay does not need a SAT solver. Regenerating extension proofs uses Kissat 4.0.5, commit `33c079a734580d31b0b11ed1552e7579b00ffe95`.
