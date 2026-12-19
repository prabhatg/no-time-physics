# LAW-0313 · What makes a string form and break on one order?

## Parameter and survivor ledger

The core question is whether the local action that produces the mass of a screened charge also predicts the tension, breaking distance and clock used to read them. The entries below have different physical inputs. No common data likelihood was fitted. Charge +2 per adjustable scalar for a future common likelihood and report structure choices separately. Theoretical tests only. Manuscript held.

| Model | Inputs or costs | Decision |
|---|---|---|
| Two fundamental vectors | Polynomial interaction k, Haar prior, two vectors per event | Interior changes loops. Perimeter bounds survive |
| Thin event vortices | f, independent signs and enclosure | Tension conditional on counts. Octet blind |
| Thick event vortices | f, core length K, transverse profile and commuting basis | Short ratios close, static octet fails |
| Vortices with 312 scalar | Same plus κ, either contour or all-site support | Contour crossing measurable, full commuting theory excluded for three channels |
| Three-state rotor | u per face, v per link, supplied regular cells | Energy tracks mass. Fails boost and naive continuum tests |
| SU(3) heat and frame | a, b, four private corner frames per diamond, full site frame | All three static plateaus on product orders. Frame spectrum matters |
| Heat, thin marks and 312 scalar | a, f and κ, elementary cells | Three plateaus at weak hopping. Heat supplies most of the tension |
| Rare motifs | Number of independent intervals or selected chain size | Conditional frequencies only |
| 312 paired fermion and scalar | Rank prescription, m or κ | Signed loops or immediate screening retained |
| 311 memory rows | Six inputs plus preferred direction | Rotation rejection retained |
| Signed response and SJ state | Density, layers, full host, boundary and access | No new spectral or readout claim |
| Constant Λ and dark matter | Independent background and history | Untouched |

## Decision

**A finite common SU(3) gauge field can support a string and mass-controlled screening in all three channels. The known mechanism here supplies a gauge action.** It has no derivation of that action from the original order. The simplest event-vortex proposal fails even with dynamical fundamental matter. A second failure appears when we ask the same count clocks and rulers to agree in moving laboratories.

![Euclidean screening plateaus and timelike boost counterexample](screen.svg)

Left, diagonal branch energies at b/a=3 with finite-width perturbation below .00037 in the plotted units. Right, midpoints of rigorous three-state bounds with vertical ranges where visible. Each line connects discrete tests. The two panels are different experiments.

1. **[What supplies tension](orientations.md).** Two site orientations leave a real, measurable relative degree of freedom. At fixed perimeter the ratio $8W_8/(6W_6)$ drops from 2 to 1.03687 on adding 8192 arms at k=1. The graph can affect the loop while every simple loop retains a perimeter lower bound.
2. **[Agent B's vortex test](vortices.md).** At f=.1, the tension is .162519 per fixed mark slot and .15 per expected Poisson event. The thin contour plus κ=4 scalar breaks at an interpolated 8.05573 slots. The thick profile gives one-cell ratios 2.21150 and 2.44956. Yet $W_8\ge1/4$ on any finite graph in the common Cartan model even after integrating the dense scalar. No positive static octet tension follows. A rare motif with 130 independent pair tests costs about $7.35\times10^{-40}$ conditional probability, with the motif choice supplied.
3. **[Constructive replacement](transfer.md).** The full frame gives interpolated transitions to complete screening at 6, 7.5 and 8 bonds in 3,8,6 for the chosen b/a. A rival with the same triplet calibration moves both composite thresholds to 6. Keeping the original single vector and adding noncommuting heat plus thin marks gives 5.786, 5.912 and 5.912 at weak hopping. Dropping the marks shifts these to 6, 6.131 and 6.131. This locates the main source of the tension. The ordinary κ=4 estimate is inconclusive for that replacement.
4. **[Independent time and distance tests](counts.md).** Both laboratories recover the same count geometry, yet at equal transverse length 8 the center rotor's normalized pair energy lies near 12 in one laboratory and near 15 in the other. Bounds do not overlap. This is a counterexample to boost covariance for that action. It has not been established for the non-Abelian field. Neither an axis transfer step nor one hop is a measured proper duration.

## Provenance, challenges and experimental meaning

Started from [#663](https://github.com/prabhatg/no-time-physics/pull/663) after checking [B #662](https://github.com/prabhatg/no-time-physics/pull/662). [Parent replay](parent.log) passed. [B #664](https://github.com/prabhatg/no-time-physics/pull/664) arrived after the first two-orientation and transfer tests and confirmed the 312 diamond, scalar quadrature, corrected subdivision bound and rotation result. Its proposal motivated the second set of tests. The two qualifications are conditioning on count versus averaging it, and swapping the realizing axes versus replacing both extensions. B has not reviewed LAW-0313.

Two independent internal reviewers saw the model assumptions. The mathematical reviewer supplied the Gram contraction, monotone spectator-arm law, a spatial-ring counterexample and a check of the transfer bound. The physical reviewer supplied the Abelian area argument, active-constraint representation, continuum objection, spatial multiplication bound and equal-triplet rival. The tilted-strip argument, vortex calculations and later single-vector heat extension are separate follow-ups. Higher dimensions, positive Lorentzian dynamics, noncommuting finite vortex cores and irregular-order face coverage remain open.

The comparison with [Faber, Greensite and Olejník](https://arxiv.org/abs/hep-lat/9710039) concerns finite core thickness. Our commuting color choice is restrictive. [Center removal work](https://arxiv.org/abs/hep-lat/9911006) found evidence for center dominance with gauge-fixing caveats. [Bali et al.](https://arxiv.org/abs/hep-lat/0505012) measured a string breaking crossover with dynamical fermions. The present predictions use no femtometer conversion. A lattice test should measure projected density, empty-area statistics and tension in the same ensemble, then compare static-light, gluelump and other allowed screening operators with the pair spectrum in a common subtraction scheme. Vary sea mass. Measure both ground-state energies and overlaps to separate a hidden screened state from a missing one. Test individual and joint loop characters under rotation. A determinant or an area fit alone does not identify the microscopic mechanism.

**Next falsifier.** Couple the same matter to a causal, two-direction propagation rule whose long-line rate follows $\sqrt{\Delta i\Delta j}$ instead of the number of null hops. Test tilted open charges before fitting the string, demand the same tension on irregular orders, and preserve the shared-link and single-charge constraints. A preferred lattice may reproduce the present failure equally well.

## Audit

[Forecast](forecast.md) · [Challenges](challenges.md) · [Tilt](boost-plan.md) · [Response to #664](review-plan.md) · [Dense sampler](dense-plan.md) · [Vector extension](vector-plan.md). Sequential local commitments, not external preregistration. Each study page distinguishes analytical reductions from finite computations. [Lean source](Flux.lean) · [19 axiom reports](Flux.log) · [Z3](gates.py) · [34 UNSAT and 10 SAT](gates.log). The formal proofs cover the stated algebra, including arbitrary label lists, without formalizing the whole lattice theory or the analytical integral arguments. All finite enumeration and interval programs contain assertions. Simulated uncertainties are in the vortex report.

Run **bash verify.sh** in the extracted directory with Python 3.12.16, [dependencies](requirements.txt), Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to built Mathlib v4.19.0. Optional --skip-lean omits compilation. Decimal [comparison](compare.py) uses absolute tolerance 2×10⁻¹⁰ or relative 2×10⁻⁸. Exact integers and fractions compare literally. The generators independently bound small signals. [Figure code](figure.py) · [Manifest](MANIFEST.sha256) · [ZIP](../../archives/LAW-0313.zip) · [SHA256](../../archives/LAW-0313.sha256) · [Fresh replay](../../archives/LAW-0313-clean.log)

## Sector ledger and emergence

No observable distinguishes a fundamental metric with exactly the same joint record statistics. The tilted comparison distinguishes different matter laws on a specified order. There is no new electromagnetic, weak, nuclear-binding, condensed-matter, fluid, plasma or astrophysical dynamics here. Their response laws, material scales and cosmological inputs remain external.

| Sector | Change or limit | Duration source | Length source | Same-record metric? |
|---|---|---|---|---|
| Gravity | Boost test rejects one matter law. No stress response | count interval with flat rule | calibrated flat null chart | Allowed |
| Vacuum/cosmology | Λ and vacuum dynamics untouched | background history | background metric | Allowed |
| Dark matter | Untouched | supplied thermal history | supplied cosmology | Allowed |
| Clocks | Hop count differs from proper-count duration | rank rectangle plus unit | laboratory geometry supplied | Allowed |
| Distance | Equal-time offsets checked independently | supplied rest orientation | meet/join counts plus unit | Allowed |
| QFT | Positive Euclidean transfer bound. Lorentzian limit open | transfer direction supplied | grid bonds | Allowed |
| Gauge/charge | Center subdivision, enclosure ambiguity and Cartan obstruction | no time in holonomy | winding records plus realization | Allowed |
| Particles/masses | Single-charge sectors independently bounded | supplied Euclidean lapse | order bonds and input couplings | Allowed |
| Quantum measurement | Shared probes, importance weights and overlap caveat. SJ untouched | prepared record windows | supplied detector support | Allowed |
| Statistical mechanics | Conditional mark law and refinement failure | equilibrium measure, no intrinsic duration | counts with supplied intensity | Allowed |
| Strong/nuclear | Screening in 3,8,6 on grids. No nuclear spectrum | imposed transfer or calibrated timelike counts | cell counts, tension and couplings supplied | Allowed |
