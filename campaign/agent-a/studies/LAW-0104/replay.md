# Replay and scope of certification

Extract the study and run from its directory with Lean, Z3, Python and GNU g++ on PATH.

~~~sh
sha256sum -c MANIFEST.sha256
bash verify.sh
~~~

The verifier checks hashes, copies the inputs into a temporary directory, rebuilds the simulation, proof logs and plot with [reproduce.sh](reproduce.sh) and verifies the new hashes. It requires no network or prior study checkout. If a different build changes floating-point output, run the reproduction script on a separate copy and compare precision and invariants. Do not replace the archived evidence. The archive checksum is external to the study. The manifest excludes itself.

[Build](build.txt) and [environment](environment.txt) record the pinned inherited environment. The notes about mpmath and decimal metrology describe earlier studies. Neither is needed for these results. GNU C++17, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, Lean 4.19.0 with Std and Z3 5.5.0 are used. Sparse singular calculations initialize with seed 104. Other simulation initial conditions are deterministic. The base-prefixed scripts document the previous implementation, with input files pinned by [interface manifest](interface.sha256).

## Timeline

Local design commits preceded the corresponding runs. Their GitHub counterparts preserve file content. The public timestamps describe publication only. The stages are not a single blind preregistration.

| Design | Public revision | Scope |
|---|---|---|
| [First](locked.sha256) | [268f0b7](https://github.com/prabhatg/no-time-physics/commit/268f0b7254d6ddaae24069a74c27b3b2b56d8eab) | Gauge model, apparatus and controls |
| [Second](strength.sha256) | [6910e2e](https://github.com/prabhatg/no-time-physics/commit/6910e2e1bba504ccde5bc8ea43bc85eb03a406fe) | Coefficient-independent and enlarged-patch challenge |
| [Third](interface.sha256) | [b19711c](https://github.com/prabhatg/no-time-physics/commit/b19711c8e49c4bee79d300b1a29284b0581b35cb) | Gradients, emission, branching, baryons and flavor |
| [Fourth](stress.sha256) | [716f34a](https://github.com/prabhatg/no-time-physics/commit/716f34a8668b463f484889cb2a1313e93ecccde2) | Metric feedback and independent local verification |

The added outgoing grid is a diagnostic supplement. In development, a magnetic rescaling script also read two-field star metadata as coefficient rows. Charge parity revealed the error. The retained script requires three fields and every corrected run has zero parity leakage. The released records supersede that invalid diagnostic.

## What the tools checked

[Gauge.lean](Gauge.lean) and [axiom output](lean.log) contain 18 checked results. No proof placeholders. The following groups have deliberately different scopes.

- Boolean parity and uniqueness of matter use transport, closedLoop and uniqueMatter.
- Injective cancellation, integer row implications and dimension counting use singleton, pair, zeroRow, sameRatio and rankOne.
- Integer support containment and generic strong induction use collar, padded and inductionOnColumns. No enumeration in Python is silently treated as a Lean theorem.
- Spectator additivity for natural arguments and integer values, the integer square cross term and equality along connected sector changes use affine, shift and chargeLabels.
- Integer analogues of flow independence, splitting and redshift use hiddenFlow, twoFlows, energySplit and nullRedshift. Real identities are also checked algebraically or with Z3. The Einstein equations and numerical trajectories are outside the kernel.

[Z3 queries](checks.smt2) give [eight exclusions and five witnesses](solver.log). A second [coverage query](coverage.smt2) gives [one more exclusion](coverage.log), on unbounded integer lengths with floor division. No unknowns. The real algebra queries clear nonzero denominators and do not encode differential evolution. The witnesses delimit the claims.

| Satisfiable case | Interpretation and check |
|---|---|
| Ratios (1,2) and (2,1) | Two differences cancel, so neither verifier splits such a row. A local algebraic witness need not extend to a whole generator. |
| Sign ±1 | Multiplying H by 1.1 or 0.9 according to a remote sign commutes within each sector. It fails the common-coefficient premise. |
| Products 3 × 1/3 and 1 × 1 | Distinct impedances with identical speed also pass the smooth functional bracket. |
| Cone sign −1 | Squaring alone admits opposite orientation. Positive orientation is an assumption. |
| Per-column change 1/1280 | Summing 128 increments gives 0.1. The full commutator calculation tests its actual effect. |

The all-length result also relies on correct geometry, Pauli algebra, the translation argument and executable enumeration. The separate verifiers were written within this study and are not independent peer review. Comparing two primes adds a consistency check, not statistical significance. The proof gives no stability constant uniform in volume.

## Reproduction map

- [Model](gauge.py), [rank](locality.py), [extension](expand.py), [induction](windows.py), [independent enumeration](independent.py), [coverage generation](coverage.py) and [near-null test](gradient.py).
- [Propagation](wave.sh), [speed variants](speed.sh), [raw projector and spectator](audit.py). The baseline energy and scale are reused across all instruments.
- [Shell](interface.py), [wave grid](outgoing.py), [mass protection](protect.py), [plasma](plasma.py), [weak rates](rates.py), [nuclei](nuclei.py), [massive transfer](radiation.py), [metric stress](stress.py), [plot](figure.py).

No experimental uncertainty is inferred from numerical refinement. The support, choices of signs, reaction rates, equations of state, initial conditions and geometries are common assumptions across many outputs.
