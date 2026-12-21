# Erdős Problem #1158: finite extremal-number certificates

## Order 11: 96 ≤ ex₃(11) ≤ 100

The [order-11 package](order-11/) gives an explicit [96-triple witness](order-11/n11_96.json) with no `K(2,2,2)`, verified by two exhaustive checkers. The original package gave a ceiling of 101 using the then-known order-10 bound of 74. With the [exact order-10 value of 73](exact-73/), summing over the eleven 10-vertex deletions gives `8m ≤ 11 × 73 = 803`, hence `m ≤ 100`. The witness is unchanged. Compared with [Danzper's updated 95–100 interval](https://github.com/Danzper/erdos-partial-results/commit/5498ad2cf7e0c7a6cd16f189987a4b67e65ec291), our witness improves the lower bound from 95 to 96; the ceiling of 100 agrees with theirs. Their [earlier tracker entry](https://erdosproblemaday.com/submission/46gnr4) lists 95–105. This does not determine the exact order-11 value or settle the asymptotic problem.

## Order 10: ex₃(10) = 73

The [order-10 proof and replay guide](exact-73/) independently certifies the exact finite value [also reported by Danzper](https://github.com/Danzper/erdos-partial-results/commit/5498ad2cf7e0c7a6cd16f189987a4b67e65ec291). It combines the [73-triple witness](n10_73.json) with an exhaustive exclusion of 74 triples. Minimum degrees 20 and 21 are excluded by checked DRAT extension proofs; minimum degree 22 is excluded by reproducible enumeration of 7,857,674 bases, not by DRAT. The packages include the source, inputs and receipts; the guide states which large proof archives are distributed. This does not settle the asymptotic problem.

### Previous milestone: 73 ≤ ex₃(10) ≤ 74

The [new certificate](upper-74/) rules out 75 triples. It checks all 301,355 bases in 589 guarded projection batches, refutes all 11,726 inequivalent 53-triple extensions and all five 54-triple extensions, and depends on the earlier order-9 and order-10 certificates below. The lower bound is still the [explicit 73-triple witness](n10_73.json), checked by two independent methods. A 74-triple witness is not ruled out; the exact order-10 value remains undetermined by this work.

### Previous milestone: 73 ≤ ex₃(10) ≤ 75

The [new certificate](upper-75/) rules out 76 triples. The exhaustive split covers 301,355 eight-vertex bases, with DRAT refutations in 589 guarded projection batches after blocking five checked intermediates. Five additional DRAT refutations show that none of those intermediates extends to 76 triples. This uses the separately certified order-9 result below. The lower bound is the [same 73-triple witness](n10_73.json), checked by two independent methods.

An [exploratory local-74 appendix](local-74/) records fixed-core and near-witness exclusions. Those are restricted computations, not a global exclusion of 74 triples. Neither package settles the exact order-10 value or the asymptotic question.

### Previous milestone: 73 ≤ ex₃(10) ≤ 76

The ten-vertex result improves both ends of [the earlier interval 72–77](https://erdosproblemaday.com/submission/46gnr4). The [73-triple witness](n10_73.json) gives the lower bound. For the upper bound, the computation rules out a family of 77 triples with 5,334 checked projection refutations and four checked extension refutations. It uses the certified nine-vertex bound and base list below. It neither determines the exact ten-vertex value nor settles the asymptotic problem. The heuristic search did not find a 74-triple witness; that failure does not rule one out.

See the [order-10 proof and replay guide](README-n10.md). Download the [order-10 code ZIP](erdos1158-n10-code.zip) and proof volumes [1](erdos1158-n10-proof-volume-1.zip), [2](erdos1158-n10-proof-volume-2.zip), [3](erdos1158-n10-proof-volume-3.zip), [4](erdos1158-n10-proof-volume-4.zip), and [5](erdos1158-n10-proof-volume-5.zip). Verify them with [the order-10 archive checksums](SHA256SUMS-n10-archives), then extract the code and volumes alongside the order-9 files. Every volume is a standalone ZIP. To check the lower-bound witness directly: `python3 finite.py check 10 73 n10_73.json`.

## Order 9: ex₃(9) = 54

Forbidding the complete 3-partite, 3-uniform hypergraph `K(2,2,2)`, the maximum number of triples on nine vertices is **54**. This independently certifies the finite value reported by [Danzper](https://erdosproblemaday.com/submission/46gnr4). It does not answer the [asymptotic question in Erdős Problem #1158](https://www.erdosproblems.com/1158).

The [54-triple witness](n9_54.json) is from Danzper's earlier result. The checker, split enumeration, and DRAT certificates in this package are separate from that computation.

## Download and verify

Download all three ZIPs and extract them into the same directory, retaining paths:

| File | Contents |
| --- | --- |
| [Code and manifests](erdos1158-n9-code.zip) | Witness, checker, split coverage program, base list, DIMACS encoders, raw DIMACS, and replay script |
| [DRAT proof volume 1](erdos1158-n9-proof-volume-1.zip) | 2,400 compressed DRAT proofs |
| [DRAT proof volume 2](erdos1158-n9-proof-volume-2.zip) | 2,934 compressed DRAT proofs |

The two proof volumes are ordinary standalone ZIPs, not pieces of a binary archive. [Archive checksums](SHA256SUMS-archives) verify the downloads. After extraction, the included `SHA256SUMS` verifies the individual files. Replay requires Python 3.10+, a C++17 compiler, Bash, and [drat-trim](https://github.com/marijnheule/drat-trim).

```sh
sha256sum -c SHA256SUMS-archives
unzip erdos1158-n9-code.zip
unzip erdos1158-n9-proof-volume-1.zip
unzip erdos1158-n9-proof-volume-2.zip
sha256sum -c SHA256SUMS
DRAT_TRIM=/path/to/drat-trim JOBS=2 bash verify9.sh
```

To check only the witness, download [finite.py](finite.py) and [n9_54.json](n9_54.json), then run `python3 finite.py check 9 54 n9_54.json`.

## Scope of the certificate

If a family with 55 triples existed, deleting a vertex of degree at most 18 would leave an eight-vertex family with at least 37 triples. The coverage program regenerates all 5,334 such base families up to isomorphism: 5,310 with 37 triples and 24 with 38, with none larger. For each representative the encoder fixes the base and rebuilds a reduced DIMACS formula for the possible extensions. Each of the 5,334 reduced formulas has its own DRAT refutation checked with `drat-trim`.

This is a split certificate: the coverage argument and base enumeration supply the connection between the reduced formulas and the original problem. The [raw DIMACS file](n9-ge55.cnf) is supplied for reference; there is no single DRAT proof for that raw formula in the package. See the [certificate details](certificate-method.md) for the coverage argument, variable encoding, and exact tool versions.
