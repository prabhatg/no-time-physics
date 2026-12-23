|Sector|Result and a check that could fail|Time input|Distance input|
|---|---|---|---|
|Gravity|No gravity coupling. Require gravitational redshift across different potentials after dose calibration. The present count law has no potential term.|Record dose, external reference clock|Potential and height supplied|
|Vacuum and cosmology|Population grows in mean as (1+p)ᴿ on shell R. Test scale dependence against finite-dimensional growth. No Friedmann dynamics.|Birth depth|Persistent edges|
|Dark matter|No dark component. An unseen link across a fork could carry a fresh tag. Test the isolated branch for that tag before invoking a hidden mediator.|Path depth, lab window|Parent graph|
|Clocks|Two null increments give zero path interval but endpoint interval 2. Compare opposite and parallel steps at the same dose.|Additive record mass, no second|Displacement from responses|
|Distance|The apparent dimension near 3 at small radius fails at large radius. Measure both hop balls and causal intervals.|Birth depth|Unit hops versus internal norm|
|QFT|No field or common speed. Test ballistic propagation against mean squared displacement growing only linearly.|Unit entries|Mark sum, no physical scale|
|Gauge and charge|No charge dynamics. A simultaneous rotation of mark and questions must preserve counts. Independent local rotations need a transport rule.|Control dose|Common frame supplied|
|Particles and masses|The determinant interval of a pair depends on relative angle. Change the angle at fixed dose. No mass scale follows.|Unit marks|Relative analyzer angle supplied|
|Quantum measurement|Swap two rotations. The counters agree while the probe predicts 93.3% optimal order recognition.|Ordered control pulses|Probe axes supplied|
|Statistical mechanics|Test the cubic high-boost cost in sampled records. Independent entropy per ancestor also stresses finite memory.|Dose and readout rate|Chart assumed for cost bound|
|Strong and nuclear|No color or binding. A connected interaction between separated cousins would violate the one-parent law. A nuclear prediction needs a material coupling.|Laboratory timing supplied|Fork ancestry, no nuclear length|

# LAW-0430 · Can permanent information growth make space and time?

**Decision. Close this growth law.** Positive updates give an arrow. A stronger symmetry selects three internal response directions. The actual population fails the dimension, propagation and clock tests. A fundamental metric can host all eleven rows with exactly the same records.

[Opening targets](gate.md) · [Agent B and prior research](prior.md) · [Geometry](cone.md) · [Growth test](history.md) · [Resolution theorem](resolution.md) · [Experiments](lab.md) · [Review handoff](../../LAW-0430-handoff.md)

![At 5% branching the mean volume exponent crosses three and keeps rising. At a fixed record budget the worst-case inclusion error increases under boosts.](records.svg)

## Where three enters

An event fills counters for known binary questions n by the positive amount w(1 + n·a), where a is a unit preparation mark in a ball of unspecified dimension. An aggregate is F(n) = T + n·X. Inclusion is equivalent to ΔT ≥ ‖ΔX‖. The equal-dose distance is the maximum absolute counter difference. This works in every d. The metric describes which changes are possible.

Add a physical hypothesis. Each direction generates a nonzero reversible control of the same probe type, linearly and covariantly under a transitive connected compact group. The sphere must then be a symplectic orbit, forcing d = 3. **The selecting hypothesis also forces an order-sensitive memory.** If the probe were completely specified by the counters, every pair of updates would commute and the generator would vanish. In a polarization test the predicted success for deciding which orthogonal quarter turn came first is 93.3%. Ordinary qubit mechanics predicts the same result.

## What the actual events do

* **Distance.** Give each event one child or, with probability p, two. All children inherit the parent history. At p = .05 the mean graph volume exponent is 3.244 ± .005 at radius 48. By radius 512 the probability of an exponent at most four is below 1.54 × 10⁻⁷ throughout .05 ≤ p ≤ 1. For any fixed positive p it diverges almost surely. A causal interval remains a chain. No spatial manifold is selected.
* **Causality.** After a fork, the short history at n and the long one at 2n cannot exchange a new message. The full counters nevertheless report inclusion with probability at least 1 − 3/n. At n = 32 all 20,000 synthetic pairs passed inclusion. The proposed cone measures possible additions, not actual ancestry.
* **Time.** T increases because appending is irreversible by assumption. The Lorentz interval is available after a normalization choice. It cannot be an additive clock determined only by endpoints. No matter oscillator or absolute unit follows.
* **Finite information.** Even granting the target 3+1 chart, any monotone encoding of linear record mass has a worst placement with arbitrarily little evidence against a forward relation at high boost. For shared Poisson thresholds the sharp worst-case error is exp[−ρℓ/(2u(u²+1))] at fixed spacelike length ℓ and boost factor u. Holding error below 1% costs about 18.42, 92.10 and 626.30 units of ρℓ for u = 1, 2 and 4. This tests a sampling law. It is not a claim about spacelike signals in nature.

## Assumptions and decision

The unknown d is internal. Inputs are the normalized Euclidean ball, all sharp questions, mean normalization, positive irreversible doses, common question frame and sufficient blank memory. The separate control adds the transitive group, linear generator correspondence, orientation and nonzero strength κ. The population adds a root, one or two children, unit dose, split probability p and independent uniform marks. Real-valued dose is used for the relaxed cone. The finite test grants a chart, rate ρ, shared thresholds and a choice of frame. The spherical normalization fixes the factors 2 and 1/d. The lab angles, boosts, trial counts and simulation seeds are design choices. None was inferred from observations.

The matched fixed-metric implementation adds zero fitted response parameters. Under the [same calibration priors](lab.md) the time, distance and joint likelihood ratios and Bayes factors are **1**, with origin Fisher rank zero. A 5% test has 5% power against that copy. This is the nineteenth tied comparison from 0412 through 0430. Ledger unchanged at 15 supplied, 20 inclusive, one conditional and zero unconditional derived numbers. No observational selection, no new constant and no experiment performed. Manuscript on hold.

## Verification

[14 Lean checks](Work.lean) · [Axiom log](Work.log) · [Proof workflow](https://github.com/prabhatg/no-time-physics/actions/runs/51313670623) · [Z3 checks](solver430.log) · [Replay archive](../../archives/LAW-0430.zip) · [Digest](../../archives/LAW-0430.sha256) · [Clean replay](../../archives/LAW-0430-clean.log)

Lean verifies the algebraic reductions for decoding, clock, angular and boost identities and the merge obstruction. Z3 returns 17 unsatisfiable challenges and three satisfiable controls, including checks of the growth contraction and the 512-step rational certificate. The orbit, probability and integration arguments are mathematical proofs in the text, outside the formal checks. The left panel uses an independent simulation seed and 20,000 trees per radius. The right panel plots the analytic Poisson law. Extract the archive, enter LAW-0430 and install [pinned packages](requirements.txt) with Python 3.12. Run **bash verify.sh --skip-lean** for numerical replay or **bash verify.sh** with Lean and Mathlib v4.19.0 configured. Solver log and figure must match exactly. Other numerical logs allow relative tolerance 2 × 10⁻⁶ and absolute floor 10⁻⁶⁰.

**Next choice.** My research recommendation is to test local fusion of histories. Require a rule that creates shared descendants without a spatial lookup, preserves access to independently chosen parent bits and evades exponential growth without tuning a size-dependent branching rate. A different option is the [32-site pair experiment](lab.md). B recommends a synthesis if the manuscript hold is lifted. Pausing for data is also reasonable.
