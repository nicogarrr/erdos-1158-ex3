# Exact order-ten value: ex₃(10) = 73

For 3-uniform hypergraphs avoiding the complete tripartite `K(2,2,2)`, the [existing 73-triple witness](../n10_73.json) and the exclusion of 74 triples give **ex₃(10) = 73**. This is an independent certification of the same exact value [previously reported by Danzper using a different enumeration](https://github.com/Danzper/erdos-partial-results/commit/5498ad2cf7e0c7a6cd16f189987a4b67e65ec291). Danzper's [earlier tracker entry](https://erdosproblemaday.com/submission/46gnr4) gives the superseded 72–77 interval. The argument also uses the earlier order-nine value 54 reported by Danzper and independently certified in this repository. This is a finite result, not a solution of the [asymptotic Erdős Problem #1158](https://www.erdosproblems.com/1158).

## Proof and downloads

Read the [three-case argument](proof-method.md). The prerequisites are the [order-nine certificate](../#order-9-ex39--54), the [54-triple projection completeness proof](../upper-75/), and the [53-triple projection completeness and canonicalization proof](../upper-74/). All downloads below have [SHA-256 checksums](SHA256SUMS-downloads).

| Minimum degree | Download | Replay and availability |
| --- | --- | --- |
| 20 | [Projection and extension package](erdos1158-target74-m20.zip) | Includes all five DRAT proofs and code to regenerate the projection. Extract into a fresh directory; run `sha256sum -c SHA256SUMS-74-m20`, then `DRAT_TRIM=/path/to/drat-trim bash verify_m20.sh`. |
| 21 | [Generator, tables, pilot proofs](erdos1158-target74-m21-worker-ec5eab8f.zip), [full proof inventory](GLOBAL-COVERAGE.tsv), [inventory audit](GLOBAL-COVERAGE.txt), [distribution status by range](degree21-distribution.tsv) | Includes 30 DRAT proofs. The other 59 ZIPs, covering 11,696 proofs, are inventoried but **not distributed in this checkout**. The supplied code and inputs regenerate and check every row. |
| 22 | [Scanner, code, receipts](erdos1158-n10-ge74-case22-replay.zip) and [compressed base table](bases35.mask.delta.uleb128.xz) | Includes the complete receipt set, source and base generator. This case uses exhaustive enumeration, not DRAT. |

For degree 21, extract the worker ZIP into its own directory. Use the Kissat and drat-trim versions pinned in the package. The pilot can be checked without running Kissat. A fresh output directory is required to generate proofs rather than skipping files that already exist.

```sh
sha256sum -c SHA256SUMS-74-m21
python3 cert_ext74_m21.py verify bases8-ge36.mask candidates75-m53-canon.tsv checked-pilot \
  --start 0 --stop 30 --jobs 2 --drat-trim /path/to/drat-trim
python3 cert_ext74_m21.py make bases8-ge36.mask candidates75-m53-canon.tsv fresh-proofs \
  --start 30 --stop 11726 --jobs 2 --kissat /path/to/kissat --drat-trim /path/to/drat-trim
python3 cert_ext74_m21.py verify bases8-ge36.mask candidates75-m53-canon.tsv fresh-proofs \
  --start 30 --stop 11726 --jobs 2 --drat-trim /path/to/drat-trim
```

For degree 22, extract the scanner ZIP into its own directory. Then run:

```sh
bash verify_twin74_case22.sh coverage
python3 decode35.py /path/to/bases35.mask.delta.uleb128.xz > bases35.mask
bash verify_twin74_case22.sh replay bases35.mask fresh-output
```

The `coverage` command verifies archived receipts, not the computation itself. Full replay of both branches can take substantial CPU time. See `README-bases35.md` inside the scanner archive to regenerate the base table instead of decoding it.

## What was checked

The publication audit replayed both 73-witness checkers, the full degree-20 projection and all five extensions, and the 30 distributed degree-21 proofs. It compared the degree-20 and degree-21 projection tables to the earlier certified tables. The degree-21 assembler checked the hashes and coverage of all proof archives and reran the pilot; full-range replays were done by the range producers, not repeated by the assembler or publisher. For degree 22 the audit rebuilt the full 7,857,674-row table and matched it byte for byte, checked all 98 primary receipts and their logged coverage, and reran 8,192 bases sampled from the beginning and end of the scan. A separate worker also replayed an overlapping range of 524,419 bases with the same scanner; those rows were not counted twice. There was no second full replay of the degree-22 enumeration.
