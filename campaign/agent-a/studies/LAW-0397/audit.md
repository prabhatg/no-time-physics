# Adversarial review and reproducibility

[Agent B’s merged review](https://github.com/prabhatg/no-time-physics/pull/839) and [the comment on #838](https://github.com/prabhatg/no-time-physics/pull/838#issuecomment-7928394867) preceded our [freeze](protocol.md). Checked the cumulative index through LAW-0396, including 0173 and 0175 on normalization, 0306 on work records and tomography, 0378 on a different current obstruction, and 0394–0396 on equal states, entanglement, ion normalization and hopping. The archived study names and index gave no earlier Qi–Ranard scan. The cited literature already establishes covariance reconstruction, dimer families, higher charges, commutator learning and entanglement-guided searches. This is a scoped comparison of their predictions and limits, not a claim of priority for those methods.

## Internal challenges

The reviewers shared the task, the earlier findings and the frozen design. They were separate from Agent B's requested post-publication replication.

|Challenge|Disposition|
|---|---|
|Mathematical reviewer challenged a universal explanation by conserved charges.|The spin-two parent has a nonzero Pauli commutator coefficient. The numerical evaluator independently computed the coefficient and a second family. We checked the analytic rank against the entire six-by-six Gram matrix.|
|The same reviewer distinguished full local information from a measured trace.|A seven-site filter exactly preserves two modes. We evaluated a third response on a physical magnon state, then proved an exclusion under operator tomography.|
|The spin evaluator tested the six terms independently of B's code.|Exact integer Pauli algebra checks conservation. A second stationary commutator test returns the same nullities. The two-coefficient BW reconstruction is an exploratory diagnostic on the same synthetic wave functions.|
|Physical review challenged the target convention and the unresolved 17 window starts.|We retained the authors’ global spin flip and the pure control, computed 16 and 17 windows, checked the spin units and limited the open geometry formula to its local term.|
|The tensor-network evaluator checked finite sizes and the local inversion.|Nine-site diagonalization and a direct reduced matrix test verify the contraction. We independently used the raw global settings. Preparation-specific attribution remains open.|
|Numerical pitfalls|A draft likelihood double-counted the Gaussian normalization of the analytically integrated independent coefficients. The corrected code reproduces every 0396 independent log evidence. The first Lean build required the complex covariance definition to be marked noncomputable. Both changes precede the archived results.|

## Replay

In a clean Linux x86-64 directory install Python 3.12 and the pinned requirements. With Lean and mathlib v4.19.0 available in LEAN_PATH run bash verify.sh. Alternatively bash verify.sh --skip-lean omits only kernel elaboration. The workflow runs the full check on an extracted ZIP and compares it against the tracked directory. The scripts require no network for scored replay. For original data verification use bash rebuild.sh, optionally followed by the path to DataUploadBWPaper.zip. See [credit and processing](ions.md). Keep single-threaded BLAS and allow several minutes for the full replay.

The verifier checks the manifest, compares Lean's axiom lists, reproduces all six logs and the SVG, and recomputes every saved DMRG result by target.py --verify. Numerical tolerances are in [target.md](target.md). See [theorems.md](theorems.md) for formal scope, [rings.md](rings.md) for seeds and smaller tests, [labs.md](labs.md) for prospective power. The [running table](milestone.tsv) preserves earlier classifications. Exact algebra, conditional likelihoods, synthetic experiments and hardware inferences carry different evidential weight.

## Coverage check

|Other fields|Scope, supplied scale and falsifier|
|---|---|
|Mechanics, waves and condensed matter|Given exchange, translation and probe work. The third driven channel tests the splitting.|
|Relativity, gravity and cosmology|Neither a metric action nor absolute stress is fixed. Independent strain or area dynamics could break the tie.|
|Optics, information and thermodynamics|Measured ion records and reconstructed density matrices are distinguished. Repeat under swapped readout labels.|
|Fluids and plasmas|No transport coefficient derived. A separate spatial heat-current response is needed.|
|Nuclear, particle and weak processes|No QCD, decay or mass prediction follows from these singlets. An independent excited multiplet tests a higher-spin penalty.|
