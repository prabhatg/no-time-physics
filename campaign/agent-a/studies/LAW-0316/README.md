# LAW-0316 · Can a layer clock run a breaking string?

## Parameter and survivor ledger

| Model | Supplied assumptions and costs | Decision |
|---|---|---|
| Staggered matter on every cover | Density, root, sea parity, charge, mass, electric cost a, path, flux cutoff and gate order | Gauss passes. Equal heights do not give commuting gates. Exact evolution still needs external duration |
| Regular Schwinger chain | Same microscopic hopping and charge law, spatial lattice, boundary, mass counterterm for the light test | Condensate and fractional tension reproduced approximately. Integer breaking moves with mass |
| Reduced color Hamiltonian | SU(3) fusion labels, Casimir cost, M, σ, κ, segmentation and truncation | Coherent screening near narrow resonances. No QCD continuum claim |
| No-pair selection and retarded determinant | Splitting, return path, survival, or retarded chains only | LAW-0315 exclusion retained |
| Gaussian circuit, spin rival | Supplied state, drive and real curl | Prior gain result tested in a different algebra with a conjugate kick |
| LAW-0313 grid models, commuting marks | Cell data, hopping, mark law | Earlier rotor boost and commuting octet failures stand |
| LAW-0312 and 311 rules | Rank hopping or preferred row | No change |
| Signed response and SJ | Kernel, host, state | No change to noise obstruction |
| Constant Λ and dark matter | Separate cosmological inputs | Untouched |

All data are synthetic or deterministic finite calculations. Units $e=\hbar=c=1$ for the Schwinger calibration. The reduced color model separately sets $M=\sigma=1$. No joint likelihood or parameters fitted to physical observations. For future shared fits charge two units per adjustable scalar and account for structural choices independently. Manuscript held.

## Answer

**Real pair formation can remove electric energy while preserving charge. The tested layer rule cannot do this generally while also preserving energy and independence of gate order.** In the exactly resonant two-event model, a unitary exchanges two field-energy units for two mass units. On a fork, two incomparable updates touch the same fermion. Swapping them changes the physical vacuum vector by 0.010877 in norm. Demanding exact local conservation of the diagonal energy can freeze even an energetically favorable five-link string. The full Hamiltonian conserves energy under ordinary continuous evolution. The physical clock for that evolution is still an input.

![Flux screening on a regular chain compared with root-to-tip diagnostics](screen.svg)

* [Calibration and all-cover test](schwinger.md). The 14-site chiral condensate is 0.15885 versus 0.15993 at infinite volume. For light mass 0.02 the quarter and half charge energy densities above zero background are 0.003091 and 0.006350. The regular integer string crosses between 3 and 5 sites of separation at bare mass 1 and between 7 and 9 at mass 2. All 24 six-event permutation orders and all 72 incomparable placements show why a height alone cannot specify the screening energy. Bounding physical flux repairs an integer path-cutoff artifact.
* [Gates, noise, stress and emergence](layers.md). At density 128, the direct clock reads 4.0000 ± 0.0020 and the overlap ruler 2.0008 ± 0.0015. The asymptotically normalized longest-chain estimate is 3.6802 ± 0.0055 for duration 4. Boost tests pass in law at the tested precision. A major finite-size bias survives. Local energy currents follow from commutators. A gravitational stress tensor is open.
* [Color comparison and tree identity](color.md). The static threshold is insensitive to positive segment lengths at fixed total width in the diagonal model. The leading transition amplitude depends on every internal cut. A tree factorization evaluates the sum over flip orders exactly. Even at the same pinned tensions and isolated wall cost, omitted virtual channels can reverse the shift of the observed resonance. In the three-link triplet example the bare crossing allows at most 0.91% coherent transfer. A shift of about 0.000055 raises conversion to 99.94% at a selected long half-period.

The common step is to retain dynamical charge and electric flux as parts of one energy budget. Both the matter sector and the observation protocol matter. The Abelian hopping is specified independently of the color model, and ordering events does not derive either kinetic normalization. These are theoretical constraints on candidates. No new empirical law has been established.

## Review and evidence

Started at [#669](https://github.com/prabhatg/no-time-physics/pull/669) after reading [#668](https://github.com/prabhatg/no-time-physics/pull/668) and checking for later feedback. [Parent replay](parent.log) was independent of new scoring. [B #670](https://github.com/prabhatg/no-time-physics/pull/670) arrived during the color work. It confirmed the rejection and route checks, skipped parent Lean, and prompted the regular calibration before the cover port. The subsequent #669 discussion prompted the separate kick, commutator and endpoint tests. Review of this checkpoint remains open.

| Challenge | Action and disposition |
|---|---|
| Independent mathematical reviewer received the color Hamiltonian and graph costs | Derived an independent resonance calculation and pointed out odd parity and mass calibration. Tested symmetric sector, binary rival, retuning and irregular cuts |
| Independent physics reviewer received the same candidate and continuum comparison | Adjoint rival, upward-channel rise, phase control and thin-wall limits included. Wrong sign and initial daughter corrected in [record](correction.md) |
| B's layer and massive Schwinger proposal | Regular benchmark passes within stated tolerances. Temporal path, odd cycles, schedule and spatial distinction remain problems |
| Later self-review | Added a physical-flux cutoff, both orientations, a fixed readout and commuting-energy gates. No independent end-to-end replication claimed |

Sequential [forecast](forecast.md), [design](plan.md), [B protocol](review-plan.md), [spatial supplement](supplement.md) and [refinements](refinement.md). The last two are exploratory. Local commits, no external preregistration. No negative case has been promoted into a calibration.

**Lean** — [41 declarations](Flux.lean) and [axiom trace](Flux.log). Covers longest-chain antichains, edge and total charge, exact resonant work, recurrence and bound implications. The full permutation argument, spectral interpretation and continuum steps are analytical. **Z3** — [queries](gates.py), [33 UNSAT and 15 SAT](gates.log), parsed assertions, fresh substitution of SAT witnesses, standalone CLI replay. **Exact** — [rational graph and path checks](exact.log). **Numerical** — [color spectra](spectrum.log), [detuning](detune.log), [Schwinger chain](regular.log), [all covers](covers.log), [spatial and split tests](spatial.log), [physical cutoff](refine.log), [kick audit](audit.log), [clock and ruler](clock.log). Local commutation and energy objections were tested on the same physical states. Finite spectra use numerical tolerances, not certified eigenvalue intervals.

Run **bash verify.sh** inside the extracted [ZIP](../../archives/LAW-0316.zip) with Python 3.12.16, [dependencies](requirements.txt), Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to built Mathlib v4.19.0. Optional --skip-lean omits recompilation. [Comparator](compare.py) uses absolute 2e−10 or relative 2e−8 on decimals and literal comparison on integers and fractions. Very narrow oscillations can be sensitive to eigensolver versions. [Manifest](MANIFEST.sha256) · [Hash](../../archives/LAW-0316.sha256) · [Clean replay](../../archives/LAW-0316-clean.log).

**Next falsifier.** Put independent quantum modes on the incoming and outgoing covers of each event. A vertex scattering map must conserve charge and energy on each input sector, handle different incoming and outgoing valences without an uncounted reservoir, and commute for incomparable vertices. Check the dimensions of these sectors first. Then demand pair transfer away from isolated resonance, a spacelike static test, and the same predictions across different valid foliations and boosts.

## Sector ledger

Metric means a fundamental metric producing the same record statistics remains possible.

| Sector | Change | Duration source | Length source | Metric |
|---|---|---|---|---|
| Gravity | Local energy continuity only. No metric response | Background evolution parameter | Supplied graph costs | Yes |
| Vacuum/cosmology | Condensate calibrated. Λ untouched | Background ground-state generator | Input circle and spacing | Yes |
| Dark matter | Untouched | Background retained | Background retained | Yes |
| Clocks | Root height is a biased duration proxy | Counts and density, root chosen | Laboratory placement supplied | Yes |
| Distance | Overlap ruler distinguished from path height | Supplied alignment | Joint records plus density | Yes |
| QFT | Massive staggered calibration and order obstruction | Hamiltonian time, tested layer count | Spatial lattice or assigned cover cost | Yes |
| Gauge/charge | Gauss, path cutoff and fork tested | Gate order and durations supplied | Flux paths and graph inputs | Yes |
| Particles/masses | Endpoint, neutral gap and crossing separated | Input kinetic scale | External source separation | Yes |
| Quantum measurement | Kick response and covariance checked | External readout time | Selected links | Yes |
| Statistical mechanics | Irregular cut average and coherent tail bounds | Records plus external observation window | Rank fractions and supplied total width | Yes |
| Strong/nuclear | Reduced 3,8,6 coherent screening. Nuclear data unchanged | Background half-period | Supplied widths and rank test | Yes |
