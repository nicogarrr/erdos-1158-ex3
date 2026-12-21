# Order ten: refutation at 75 triples

For the complete tripartite 3-uniform hypergraph `K(2,2,2)`, the new certificate gives **73 ≤ ex₃(10) ≤ 74**. The [73-triple witness](../n10_73.json) is unchanged. Whether 74 triples are possible remains open here, as does the asymptotic question in [Erdős Problem #1158](https://www.erdosproblems.com/1158).

The [proof and replay guide](proof-method.md) explains the degree split, the 589 guarded projection refutations, and the extension refutations for five 54-triple cores and 11,726 representatives of 53-triple cores. This certificate builds on the [order-nine result](../#order-9-ex39--54) and the [earlier 76-triple refutation](../upper-75/); in particular, the latter certifies completeness of the five-row 54-triple table. The [local-74 appendix](../local-74/) is not part of this upper-bound proof and does not rule out 74 globally.

## Downloads and replay

- [Code and tables](erdos1158-n10-ge75-code.zip)
- Projection proofs: [1](erdos1158-n10-ge75-proof-project-1.zip), [2](erdos1158-n10-ge75-proof-project-2.zip), [3](erdos1158-n10-ge75-proof-project-3.zip), [4](erdos1158-n10-ge75-proof-project-4.zip), [5](erdos1158-n10-ge75-proof-project-5.zip)
- Extension proofs: [1](erdos1158-n10-ge75-proof-extend-1.zip), [2](erdos1158-n10-ge75-proof-extend-2.zip), [3](erdos1158-n10-ge75-proof-extend-3.zip), [4](erdos1158-n10-ge75-proof-extend-4.zip)
- [Archive SHA-256 manifest](SHA256SUMS-n10-ge75-archives)

Verify the ten ZIPs, then extract them into the same directory, retaining paths. Run `DRAT_TRIM=/path/to/drat-trim JOBS=2 bash verify75.sh`. No SAT solver is required for replay. Check the prerequisite certificates separately, as described in the proof guide.

The publication audit checked every archive and extracted-file digest, every proof file's coverage, every listed 53-triple projection's validity, and regenerated the canonical table byte for byte. It independently replayed all five 54-triple extension proofs and sampled six projection batches (2,859 base rows) and 150 proofs of 53-triple extensions across both encoders. This is distinct from the full replay supplied with the certificate.
