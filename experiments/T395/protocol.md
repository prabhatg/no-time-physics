# T395 · Pair-singlet return after two coherent exchanges

Split a single crossed-pair pulse into two contacts. The rival inserts an unread pair meter between contacts.

Selection rationale: An independent branch starting from B126 and B136 tests whether recoupling at a single non-Abelian vertex preserves information invisible to single-contact spectroscopy. This branch does not depend on outcomes of concurrent B138–B147 experiments.

## Rules, registered forecasts and failure conditions

For each prescribed exposure τ, U = I + (exp(−i g τ) − 1)P, where P is the singlet projector on the contacted pair. In the singlet sector the 12, 23 and 13 projectors are outer products of (1,0), (1/2,√3/2) and (1/2,−√3/2). The sign convention cancels inside each projector. A read-and-forget event maps ρ to PρP + (I−P)ρ(I−P).

Probability of the indicated local projection. Positive residual means a predicted excess of that outcome. The pair apparatus receives the local pair labels and reports one singlet/non-singlet bit. The commutator analyzer, only used for T396, is a separately specified joint coherent analyzer on the entire vertex. Neither apparatus reads the wavefunction or a geometric length.

The eight fixture settings, calibration observation, solving branch, and units are in [inputs.json](inputs.json). Case 0 is a null or symmetry control; cases 1–7 make an intervention. All eight count in the score. Exact candidate and rival predictions are in [forecasts.json](forecasts.json). The comparison is deterministic and prospective within the synthetic model. The model-specific physical inputs have been deliberately made available to the benchmark. There are no fitted observational data or statistical p-values.

Each programmed profile issues 4,096 readouts. Multiples of 37 miss return. Among remaining identifiers multiples of 53 exhaust the record. Both masks are independent of the outcome. Returning records are a deterministic equal-weight quantile sample of the Born distribution for that profile. We retain counts for positive, accepted-negative, and vetoed readouts; conditional observables divide by accepted returns. The masks test accounting, and claim no rate of physical detector loss. Calibration is an analytic single-fixture ideal readout. We reject a predictive rule for this grid if any absolute forecast-minus-observed residual exceeds 0.01 probability units. An independent exact-to-candidate deviation above 1e-4 triggers a numerical review, including for conditional readings.

## Benchmark and assumptions

The forecast acts on two SU(2)-singlet multiplicities. The reference diagonalizes 16-state tensor-product spin operators assembled from bit swaps. At every preparation it tests zero total spin and unit trace to 1e-10. The projectors and schedule are shared physical inputs; no numerical integration step is used.

Four j=1/2 legs meet at one vertex. SU(2) Gauss singlets, Hilbert tensor product, pair Hamiltonian proportional to its singlet projector, reciprocal exchange, exponential unitary gates, projective Born measurement, and ℏ=1 are supplied. The programmed signed pulse exposure is an external temporal unit and the order is externally controlled. Neither spatial length, light speed nor G enters. This tests a non-Abelian finite-vertex kinematic sector; it supplies neither continuum SU(3) QCD nor spatial gauge propagation.

## Relation to earlier work

The starting point is B137, with 95 original archives through B136 replayed and five B137 recalculations. [Barbieri, Quantum tetrahedra and simplicial spin networks (1997)](https://arxiv.org/abs/gr-qc/9707010) supplies physical context; none of its numerical data were used to score these fixtures.
