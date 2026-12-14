# LAW-0147 · Colored masses, vacuum selection and a clock-free forecast

**An exact small deformation lifts one Q pair and one Qc pair. It leaves all nine complex-structure velocities available at first order.** The joint family also lifts two lepton pairs. Three net families and ten additional pairs remain. Neither family selects the observed vacuum.

[Design](protocol.md) · [Review and challenges](review.md) · [Next test](next.md) · [Previous study](../LAW-0146/README.md) · [Evidence](../../../../docs/evidence-law-0147.md)

## What can be derived

Inherit the Tian–Yau quotient, classical standard embedding, fixed interior polarization and order-three Wilson line of [0145](../LAW-0145/spectrum.md). The shorthand 0111 means the diagonal coefficients of the mixed equation on two Fermat cubic surfaces. Labels start at zero. Ranks and surviving pairs are in L,Q,Qc order. Under the Wilson projection there are fourteen vectorlike pairs before lifting. The net count of three comes from the index with the chosen bundle. It does not fix the spectrum.

|Test|Result|Limit of the inference|
|---|---|---|
|[Directed extension](twist.md) at 0111|All ordered products of 12,13,16,17 vanish on cochains. The exact connecting map has lepton determinant $-u_{13}u_{17}$ and both color ranks one for $u_{16}\ne0$.|Local freeness tested including a singular control. Classical D-flatness holds sufficiently close to the stable tangent bundle.|
|[Twisted cohomology](twist.log)|At pure 16 the copy and conjugate triples are (9,6,6) and (6,3,3). Jointly they are (7,6,6) and (4,3,3) generically.|Exact massless counts in this family. No normalized mass gap computed.|
|[Limit plane](limit.md)|Along $(\epsilon,1,1,1)$ the surviving basis is 0 through 13 plus 18,19. Eight constraints occur at first order, two at second. At 1110 the basis is 0 through 13 plus 17,18.|16 lies outside the 0111 plane. Semicontinuity excludes specialization from the specified seven-copy family.|
|[Geometry response](motion.md) and [F terms](fterm.md)|A compensator with a pole at zero permits every infinitesimal geometry variation at fixed nonzero pure 16 or 23. The mixed Serre pairing vanishes along the directed family.|No infinitesimal pinning by that Atiyah map. The geometry F argument needs the common classical superpotential and base F-flatness. Finite continuation is open.|
|[1110](components1110.md) and [0111](components0111.md)|The full homogeneous cubic bundle obstructions contain 294 and 330 nonzero coefficients. Six and nineteen reduced components respectively. Maximum total linear mass ranks six and seven.|The unrestricted target (5,2,2) fails on every component at fixed geometry. These are necessary tangent tests. Higher-order masses remain possible.|
|[Charged route](charged.md)|Explicit N and conjugate, right-neutrino and conjugate backgrounds solve the displayed moments. One alignment leaves at least three extra down pairs under its residual symmetry.|Other alignments evade this bound. The actual effective quartic and simultaneous radial F equations remain open.|
|[Independent projection](projection.md)|A different resolution with 2,906 columns gives 16 invariants at 1111 and 2211, then 24 and 26 at 1110 and 0111.|Settles 16 versus 20 for the specified object only.|

The pure colored direction disproves the inference from failing to lie in a particular limit plane to necessarily freezing a complex modulus at linear order. It does not exclude nonlinear stabilization. The leading geometry equations checked on the other components cannot establish D-flat finite vacua. All small stable deformations conserve the Chern classes. The anomaly sources, the topological gauge threshold and curvature couplings inherited at fixed classes in [0144](../LAW-0144/threshold.md) cannot distinguish them. The charged complex, spectrum and light-field running can. Vacuum selection remains an independent problem.

## A proposed observable

[Derivation, apparatus, exact tests and counterexamples](observer.md). An observer given the lepton pair count and absolute left running can predict a held-out color mark **if the colored multiplicities agree** and the specified response is stable. The probabilities among retained events are 3/11 and 9/29 for pure and joint. The same spectrum fixes a visible radiation weight in an ideal thermal window. Hidden detector states and pairwise independent histories defeat extrapolation from calibration alone. These forecasts require no time reading. They assume causal order and a scattering law. No measured data, clock emergence or unified theory is claimed.

|Area|What enters or follows here|Independent way to challenge it|
|---|---|---|
|Mechanics, waves, special relativity|Local scattering and balanced recoil assumed, no dispersion law derived|Resolve recoil and energy closure under reversed incidence and boosts|
|Quantum information and measurement|Transient quantum instrument and one-use forecast register|Vary polarization and test the third conditional mark at equal energy|
|Optics, atomic and molecular physics|Prepared channels and energy standards supplied|Exchange analyzer materials and energy references independently|
|Particles, fields, electromagnetism, strong and weak interactions|Exact holomorphic ranks in a selected supersymmetric theory, weak probe assumption|Measure all three absolute slopes and inclusive thresholds without reusing mark counts|
|Nuclear physics|No confinement or hadron scale derived|Compute a bound-state ratio after genuine gauge breaking|
|Condensed matter, statistical mechanics, thermodynamics|Ideal degrees of freedom, no material memory lifetime|Compare entropy and heat independently, audit reset work and losses|
|Fluids and plasmas|Relativistic equilibrium assumed, transport absent|Compare pressure and susceptibility across the proposed window|
|Gravitation, astrophysics, cosmology|Fixed gravitational data and conditional visible radiation density, G supplied|Check independently inferred expansion after accounting for hidden radiation|
|Time and distance|No clock or distance reading in the forecast, energy ratios and causal carriers supplied|Vary spacing, overlap and route while retaining all unrecorded outputs|

## Reproduction and proof boundary

Extract the [archive](../../archives/LAW-0147-replay.zip) and run **bash verify.sh** inside LAW-0147 with the [listed dependencies](environment.txt). It checks the [manifest](MANIFEST.sha256), reconstructs in a temporary directory and hashes the results again. The slices and verbose intermediate ideals are regenerated. [Checksum](../../archives/LAW-0147-replay.sha256) · [Clean replay](../../archives/LAW-0147-clean.log).

[Lean](Transfer.lean) checks 34 implications and arithmetic controls, with [axioms](Transfer.log). [Z3](queries.smt2) checks 252 cases, 244 unsatisfiable and eight satisfiable, with [standalone replay](standalone.log). Two additional charged-sector queries run in [charged.py](charged.py). The cochain, polynomial and geometric claims rely on their stated algorithms and mathematical arguments. Kernel checks cover consequences under hypotheses. No T/G allocation. Manuscript on hold.
