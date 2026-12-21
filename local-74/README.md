# Work in progress: local exclusions at 74 triples

Neither check below excludes a 74-triple K(2,2,2)-free family on ten vertices in general. They constrain only the stated fixed-core extensions or the indicated neighborhood of a single labelled witness, and do not improve the global upper bound.

[Download the replay package](erdos1158-n10-local74.zip) and verify it using the [archive checksum](SHA256SUMS-archives). The paths below refer to files in the extracted package.

## Fifteen fixed nine-point cores

For each fixed core, the question is whether one can keep **all** edge and nonedge decisions among its nine vertices and add any triples incident with its tenth vertex to reach at least 74 triples. The fixed cores are the ten single-vertex deletions of `n10_73.json`, the published `n9_54.json` from [Danzper's partial result](https://github.com/Danzper/erdos-partial-results/tree/main/erdos-1158) (commit `1275b97ba4ffbd50d3f9cb8341d4fc5a7ed5978b`), and the four nine-point 54-triple intermediates specified by `candidates.tsv` and `bases8.mask` from the n=10 upper-bound calculation.

For each core, `fixed74_cert.py` substitutes the fixed decisions into every eight-transversal forbidden clause, assigns 36 fresh variables to triples containing the missing vertex, and imposes at least `74 - |core|` selected fresh triples. Each formula is UNSAT. The exact reduced DIMACS files and binary DRAT proofs are in `fixed/`. The command below regenerates and byte-compares the DIMACS and checks each proof using `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`). The solver used was Kissat 4.0.5, commit `33c079a734580d31b0b11ed1552e7579b00ffe95`.

```sh
sha256sum -c SHA256SUMS-local74
python3 fixed74_cert.py verify fixed --drat-trim /path/to/drat-trim
```

`fixed-receipt.txt` records all accepted proofs and core sizes. The criteria selecting the four projected cores were necessary for a hypothetical 77-edge family, not for one with 74.

## Exhaustive swaps around `n10_73.json`

The run exhausts `r = 0,1,2,3,4,5,6` deletions from the given 73-edge witness, with exactly `r+1` additions from the edges not in that witness. In particular, there is no 74-edge family sharing 68 or more edges with the exact witness labelling, and the run also excludes sharing 67. Any 74-edge family with such overlap after a relabelling could be relabelled back to this exact witness, so the result also applies with the overlap measured after arbitrary relabelling. This does not claim that all 74-edge families have such an overlap.

Completeness: every 74-edge family within this neighborhood has a unique deletion set and addition set. For any deletion set, a candidate addition is eliminated if some forbidden block whose only edge outside the original witness is that addition has no deleted edge. All surviving additions are examined in increasing order. A subset of additions is rejected precisely if it completes a block whose original-witness part has not been deleted. This pruning cannot remove any valid extension. For each `r`, the recorded number of deletion sets checked equals `binomial(73,r)`.

`swaps-receipt.txt` is a computational exhaustion receipt, not a DRAT proof. Replay (Bash, Python >= 3.10 and a C++17 compiler with unsigned 128-bit support, e.g. GCC):

```sh
bash verify_swaps74.sh
```

This regenerates the forbidden blocks, verifies the input witness, recompiles the enumerator, reruns each radius, then compares the full receipt byte-for-byte. It took about 26 seconds on one CPU in the original run.
