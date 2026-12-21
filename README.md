# Erdős Problem #1158: a split certificate for ex₃(9) = 54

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
