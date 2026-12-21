# Formal scope, history, challenges and cost

## Dependency graph

~~~mermaid
flowchart TD
  A[H1 and H2 sampling and cone] --> M[Common dimensionless readings]
  B[H3 matter and detector] --> M
  C[H4 subtraction freedom] --> S[Unseen contact terms]
  D[H5 universal soft coupling] --> S
  E[H6 source and offset] --> O[Visible total and hidden split]
  M --> J[H7 joint observation law]
  S --> J
  O --> J
  J --> K[Kernel criterion]
  K --> N[Compensated changes]
  K --> P[Identifiable ratios]
  K --> X[One extra measurement]
  X --> F[Flight and gain challenges]
~~~

Arrows show the physical interpretation of the model. Only H7 and the algebraic definitions are needed for the abstract theorem. [Work.lean](Work.lean) and [axiom output](Work.log) are the theorem ledger. 'Ident' through 'overlap' and 'oneMore' address general functions and linear channels. 'invariant' through 'identifiedVac' construct explicit observation pairs and decoders. 'poissonCell', 'homogeneous', 'powers' and 'twoReaders' are the scaling algebra. 'slope', 'five', 'contrast' and 'composition' are conditional finite spectral steps. 'oneExit' is the laboratory cross product. 'current' through 'single' include the stress and Hessian identities. Lean does not derive probability laws, dispersion integrals, Einstein evolution, experimental performance or the global continuum reconstruction. Several small algebraic checks are supportive only. No count of theorems is a count of discoveries.

[Z3](gates.py) checks 32 real arithmetic queries including additive log changes, rank, bounds and witnesses. SAT models are re-evaluated against the encoded constraints. The five missing-channel shifts also have independently computed rational witnesses in [records.py](records.py). For the log kernel, exponentiating changes gives positive ratios. The unit tests are witnesses of freedom, not exhaustive invariance proofs. The sign and determinant gates take the physical reductions as hypotheses. No solver timeout or unknown. Arb is used for interval signs, counts, cosmological bisection and flight comparisons, with displayed values rounded. Floating modes are checked by polynomial residual and sign against the analytical cubic. The first 180-bit trajectory check lacked precision to bound a tiny series remainder, so 360 bits are used. [Initial Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/50727043718) had syntax, reduction and ring-closure failures, corrected in the [second run](https://github.com/prabhatg/no-time-physics/actions/runs/50727322075). The latter has two style warnings.

## Prior work and independent challenges

[History](history.tsv) screens all 378 earlier identifiers with [screen.py](screen.py), inherited summaries and the parent cumulative index. Regenerate in the full checkout from this directory. This is a relevance review, not a fresh proof replay of 378 archives. The eight immediate reports and the cited topic files receive specific treatment in [selection](selection.md). The pulse-area benchmark remains an instrument control. Limited capture and full reconstruction differ.

|Earlier work|What survives and how it was challenged|
|---|---|
|0050, 0106, 0116–19, 0163–69|Reservoir, pressure, unit and vacuum objections survive. Explicit strain work, clock resources and response derivatives added.|
|0194, 0207, 0221, 0237–39|Pole normalization and moving stress require independent checks. Local sound stability does not imply causal gravitational stability.|
|0256–61, 0276, 0289, 0298, 0308|Collision, momentum and extra-mode problems persist. Supply the preparation and state space in addition to the order.|
|0326–28, 0335–37, 0350–54, 0365–70|Support, shear, sampling and static mimicry motivate the joint observation law. A hidden gain can survive arbitrarily many order samples.|
|0371–74|Cone symmetry, recoil transfer, conformal compensation and matched matter slopes become separate assumptions.|
|0375–78|Spectral ratios, contact polynomials, the census and local momentum transfer have different measurement channels. The failures cannot simply be conjoined.|

Agent B's [#798](https://github.com/prabhatg/no-time-physics/pull/798) was latest at first check. [#800](https://github.com/prabhatg/no-time-physics/pull/800) then supplied an independent replay of 378 and a stronger hypothesis to test here. It has not reviewed these new results. [First design](https://github.com/prabhatg/no-time-physics/commit/b7f68cc8c5a7d5ef08b12c1199cedde8a4fc30b6) and [extension](https://github.com/prabhatg/no-time-physics/commit/b74e9dd524f822fce38e3ae2c5db6550e2e4f30d) precede scoring. The literature and reviewers' analytical expectations were visible. The two reviewers below were separate agents given the proposed rules, not hidden test results or scoring code.

|Challenge|Disposition|
|---|---|
|Mathematics reviewer supplied thinning and overlapping branches, asked for a common kernel|Resolved for the explicit observation family. Retract the unrestricted inference from H1–H6.|
|Same reviewer supplied priority returns, cyclic ordering, arbitrary detector gains and a prestressed inclusion|Reproduced with exact permutations, odds and strain work. Unrestricted hidden stores remain open.|
|Physics reviewer independently derived the Routh array and mixed temperature derivatives|Matched eigenvalues and determinant. Replaced one heat/compression coefficient by a reciprocal completion. That model pays for a hidden entropy store.|
|Physics reviewer flagged support reaction and double counting relaxed water coefficients|Restricted to internal forces and a hypothetical frozen/relaxed comparison. No inference of η from the two measured water zeroes.|
|Self-review after forecast added velocity distribution and paired inversion|Analytic and independent series comparison, point and two-stream calculations. A distributed cloud survives one distance. No independent experiment or blind reproduction of that extension yet.|

## Which additional physics is worth testing?

The score is the number of **new independent dimensionless targets measured in that row** minus twice the count of new freely adjusted response coefficients. It is an exploratory design cost, not statistical AIC. Apparatus calibrations and nuisance variables are listed separately. The models use different records, so the evidence tiers refer to the stated tests only. All rows select zero new fundamental constants from axioms.

|Change and prior overlap|Gain|Free|Score|Evidence and cost|
|---|---:|---:|---:|---|
|No additional reading|0|0|0|Explicit common-law witnesses remain.|
|H1 fix density in units (373,378)|0|0|0|Supplies an absolute standard. It does not select a dimensionless constant.|
|H2 compare two species' propagation (371,372)|1|0|1|A speed ratio with shared path and launch. Synchronization and dispersion remain.|
|H3 swapped odds (378 routing)|1|0|1|Requires fixed efficiencies and a known injective branch law. Otherwise only an odds ratio.|
|H3–5 normalized atom comparison (372,375–76)|1|0|1|Best supported for a gravitational target. Requires five channels, shared response and independent source mass. With free relative gain the gain in targets vanishes and score falls to −2.|
|H4 add a static response to the cut (376)|1|0|1|One normalized contact coefficient per independent reading with support calibrated.|
|H5 extra universal scalar of unknown amplitude and range (375)|2|2|−2|Only a resolved nonzero pole and calibrated multi-distance geometry can deliver both. At zero strength the range disappears.|
|H6 curvature reading with known background matter (350)|1|0|1|Total dimensionless curvature only. A free offset still hides the split.|
|H6 pure delayed pressure (378 current)|1|2|−3|Best-case gain is the transfer amplitude with a resolved lag. Nonzero cold version fails stability.|
|H7 reciprocal storage and a resolved pole|1|2|−3|q and τ fit, modulus transfer then predicted. Ordinary bath degeneracy remains.|

**Evidence ranking for the new designs.** As forecast, the common-phase comparison is the least speculative gravitational measurement, since its ingredients have independent laboratory demonstrations. Next is the reciprocal storage transfer with an ordinary material competitor. Last is the pure delayed cold model, rejected internally. Swapping and range scans are controls previously tried in related forms. The ranking is qualitative, not a comparison of exclusion likelihoods. The precise joint atom geometry and stress derivative test were not identified in the history screen. Other prior work may exist.

**Additional breadth.** In weak interactions a calibrated decay branch and known phase space could test H3. No weak dynamics are deduced. In electromagnetism and optics test recoil against independent photon counts. QFT and relativistic mechanics require the stated stress and soft-limit assumptions. In condensed matter and fluids test the same loss pole. In plasmas, longitudinal fields and anisotropic stress can replace the scalar pressure, so a transverse measurement is necessary. Astrophysical growth and drag require a separate perturbation evolution. For a white noise interpretation retain the [XENONnT and Ge comparison](../LAW-0378/ge.md), [Pathfinder and cantilever budget](../LAW-0378/mechanics.md) and [three-photon control](../LAW-0378/optical.md). None supplies a free energy source.
