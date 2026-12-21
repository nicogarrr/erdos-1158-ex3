# Erdős problem #1158: the 10-vertex extremal number

Let `ex₃(n)` be the maximum number of triples in a 3-uniform hypergraph on `n` vertices without a copy of `K(2,2,2)`. The 73-triple witness and the three-part 74-triple exclusion give **ex₃(10)=73** as a mixed computational result. This is a finite value, not a solution of the asymptotic problem.

## Lower bound

`n10_73.json` contains 73 distinct triples on ten vertices. The supplied checkers verify the witness in two ways: `finite.py` enumerates all forbidden pair-transversal configurations and `check_links.py` tests for a 4-cycle in each common-link graph.

```sh
python3 finite.py check 10 73 n10_73.json
python3 check_links.py 10 73 n10_73.json
```

## Upper bound

If a free family with 74 or more triples exists, retaining exactly 74 triples preserves freeness. By the earlier certificate `ex₃(9)=54`, deleting any vertex leaves at most 54 triples, so every vertex has degree at least 20. The sum of the ten degrees is 222, so the minimum degree is 20, 21 or 22.

| Minimum degree | Reduction and exclusion | Evidence |
| --- | --- | --- |
| 20 | Deleting a vertex of degree 20 leaves 54 triples. The completeness proof accompanying the exclusion at 76 triples gives exactly five projected rows after the second, minimum-degree deletion and canonical relabeling. Fix each row and require exactly 20 new triples and degree at least 20 at every old vertex. | Five of five extension DIMACS formulas have checked DRAT refutations. |
| 21 | Deleting a vertex of degree 21 leaves 53 triples. The completeness proof accompanying the exclusion at 75 triples gives 25,367 projected rows, or 11,726 distinct isomorphism classes on nine points. Fix one representative of each class and require exactly 21 new triples and degree at least 21 at every old vertex. | All 11,726 extension DIMACS formulas have checked DRAT refutations. |
| 22 | Choose a pair attaining the maximum codegree `c` among pairs whose two endpoints have degree 22. The sum of codegrees over such pairs forces `c≥5`. Deleting the pair leaves `30+c≥35` triples on eight vertices. Regenerate the canonical base table and exhaust all possible pairs of links and their joint support for each base, using the necessary degree and codegree constraints. | An exhaustive, reproducible enumeration over all 7,857,674 canonical bases returned no witness. Source, base-table generation and complete range receipts are supplied. This sector is not a DRAT certificate. |

For the smaller projection cases, it is the earlier **completeness of the projected tables**, rather than earlier extension failures at 75 and 76, that is reused. The target-74 DIMACS extensions are separate. The minimum-degree-22 branch uses a different second deletion, so it does not assume the second deleted vertex has globally minimum degree in a 52-triple projection. The full argument for its pair choice, link symmetry, sound pruning, terminal checks and replay is in `README-twin74-case22.md`.

Checking the archived range receipts verifies source identity, file integrity and exhaustive index coverage of the recorded runs. It does not independently replay all computations. The degree-22 scanner is available for independent reproduction and was audited separately, including the reduction, pruning conditions, independent regeneration of the complete base table, and comparison of the recursive single-link stage against direct enumeration on 12 sampled bases. Do not describe the full 74-triple exclusion as DRAT-certified.

`GLOBAL-COVERAGE.tsv` and `GLOBAL-COVERAGE.txt` record the degree-21 proof inventory: 60 entries covering exactly `[0,11726)`, with the base table and candidate table hashes. The range producers replayed their DRAT proofs on regenerated formulas. The assembler checked all archive contents and manifests and independently replayed the 30-row pilot, not the other proof ranges. The degree-22 receipt inventory is separate and is named `receipt-index.json`. It lists the runs used for the enumeration and is not a proof-file manifest for DRAT.
