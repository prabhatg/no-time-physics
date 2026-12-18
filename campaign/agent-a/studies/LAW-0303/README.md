# LAW-0303 · Which part of a positive wave cannot come from ordinary event counts?

## Parameter and decision ledger

| Candidate | Supplied or fitted | Decision |
|---|---|---|
| Positive continuum G | D, c, U fixed by the parent matching convention. Scale ℓk external | Retain as continuum benchmark. Its exact inverse needs a null distribution and a nonanalytic interior |
| Original BD and six-layer repair | Original fixed, one shape coefficient for the repair, +2 if fitted | Original has a growing mode. Both have certified negative spectral intervals |
| Eleven layers | Six infrared constraints and five calibration points fix eleven coefficients. Five extra interpolation freedoms before calibration | Two of six held-out points within 1%. Noise excludes the proposed use |
| Direct pair rule | Poisson density and r supplied, +2 if r fitted | No r passes the joint test across sizes |
| Finite positive covariance | Global state prescription, alternative adds .01 projected noise | Same response and uniform variance permit different split readings |
| Mirror half with Spin(10) squares | Hopping, depth, choice of cut and g supplied, +2 if g fitted | Uniform low-window obstruction in part of the scan. Remaining couplings open |
| Gauged X and cold relics | +4 for breaking scale and coupling, hot history conditional | Previous window retained. No demonstrated dark matter |
| Vacuum | Constant Λ reference, E prior and optional axion branch retained | No new likelihood. Preserve four earlier fitted thresholds and exclusion of the imposed 3 GeV pair |

Penalties use two per fitted parameter at common likelihood. Synthetic interpolation is not a physical likelihood comparison. The manuscript stays on hold.

## Main result

The [review of 200 studies](review.md) identifies a recurring problem. Matching one observable rarely forces its transfer to a second instrument. Here a rule can match five spacelike momenta, the leading gravitational coefficient and a finite positive state test separately, while failing the physical mass-spectrum test. These statements involve different candidate rules and tests.

1. **[Inverse and sign theorem](inversion.md).** Every nonzero ordinary real finite Poisson layer kernel of the specified four-dimensional scalar form has both signs of continuous spectral density arbitrarily far along the timelike cut. This strengthens the earlier ultraviolet obstruction. It extends to an integrable analytic class. The exact target requires a light-cone term plus a square-root correction in volume. No ordinary sequence of count weights generates both.
2. **[Gravity](gravity.md).** A regulated volume rule yields −R/2 on the weak de Sitter constant test. A flat-identical conformal completion yields −R/6. The first rule needs a specified infinite-past prescription. No general Einstein equation, scale selection or stress coupling follows.
3. **[Mirror](slab.md).** For g/2=30, weak depth at least two and a B cut, over 45.73% of the normalized probe weight remains within .1 of zero at the first three unwanted corners, and over 28.6% remains on the adjacent layer. Lower couplings require a correlated calculation.
4. **[What an observer can read](records.md).** On 32 finite orders a positive covariance exists. A second covariance with identical commutator and uniform response changes both time-split and transverse measurements. These are synthetic experiments. No new force, particle or cosmological component is established.

![Held-out errors and interface lower bounds](check.svg)

## Sectors and emergence

A fundamental metric giving the same records remains allowed **in every row**. No absolute standard has emerged. Source tagging, state selection, time evolution and light-speed conversion are explicit inputs where used.

| Sector | Change | Duration source | Length source | Falsifier or next test |
|---|---|---|---|---|
| Gravity | Factor-three curvature ambiguity | order and supplied expansion history | counts with given density or background metric | curved wave and stress together |
| Vacuum and cosmology | Rescored action statistics, prior comparison unchanged | prescribed cosmic background | diamond counts plus ℓ | held-out expansion history |
| Dark matter | Inverse atom is a matter zero. Lifetime unknown | no lifetime derived | ℓk fixes the mass unit | production and decay calculation |
| Clocks | Equal uniform variance hides split noise | event records in externally tagged gates | reference region imposed | independent counter |
| Distance | Transverse split distinguishes states | synchronized masks supplied | membership records, supplied orientation | mask displacement |
| QFT | Inverted positive target, proved sign recurrence analytically | retarded order with prescribed Laplace scale | ℓk supplied | non-Poisson null channel |
| Gauge and charge | No dynamical gauge extension | Hamiltonian input | paths and charge reference supplied | same channel with charged insertion |
| Particles and masses | Low mirror weight bounded from below | frequency records and imposed hopping | lattice supplied | lower-coupling spectroscopy |
| Quantum measurement | Positive finite states remain nonunique | full-diamond preparation and masks | detector profile supplied | predict early gate from past alone |
| Statistical mechanics | Layer interpolation amplifies fluctuations | finite preparation windows | sampled counts in fixed regions | variance at a second resolution |
| Strong and nuclear | No new confinement or nuclear result | no decay time derived | no nuclear scale derived | Wilson loop and actual gap |

The condensed-matter simulator uses an imposed drive. Optics and atomic interferometry still need a detector coupling. No new equation of state, plasma transport, weak-decay rate or fluid closure was derived. The light speed and phase per action are inherited. Material recoil and thermodynamic reset costs remain open.

## Review and reproducibility

The [source map](catalog.md) and [hash list](reports.sha256) cover 0103–0302 at [#642](https://github.com/prabhatg/no-time-physics/pull/642). [B #643](https://github.com/prabhatg/no-time-physics/pull/643) on #641 arrived after the parent and motivated this inverse problem. [Forecast](forecast.md) · [Finite comparison](finite-plan.md) · [Parent replay](parent.log). The timeline distinguishes pre-scoring plans from analytical input already known when writing them.

| Review challenge | Disposition |
|---|---|
| Two internal reviewers independently derived the mass atom and Mellin pair, warned of divergent sharp cutoffs and proposed competing curved completions | Included a regulated proof, ordinary chordal rival, and certificate of repeated sign reversal. One reviewer used the shared series to check Bernstein signs |
| Independent physical reviewer tightened the mobile interface bound | Included the parity split, neighboring-star estimate, direct layer detector and independently coded Arb evaluation. The full many-body proof remains a written argument |
| B asked for a six-layer test and intermediate scan | Certified broad negative intervals and corrected the quadratic log matching. The mobile scan uses an explicit self-energy approximation alongside volume-uniform interacting bounds. No exact transition location |
| Post-review data choices | The stronger sign theorem, signed intervals and competing state probes are analytical or exploratory. No experimental data were fitted. External review of this checkpoint remains open |

Run **bash verify.sh** in the extracted archive with Python 3.12.16, [dependencies](requirements.txt), Z3 4.15.4, Lean and Mathlib 4.19.0, MATHLIB_ROOT pointing to the built Mathlib, and GNU utilities. The optional --skip-lean uses the recorded output. The archive contains all three historical raw inputs and their hashes. For the optional historical map use **python review.py ../../../..** from the study in a full repository with all 200 reports. The script reads the index and reports, extracts navigation excerpts and joins the hand-written comparisons. Verify reports.sha256 from the repository root. Sibling study links require the repository.

[25 Lean declarations](Inverse.lean) with [axiom log](Inverse.log) and [17 UNSAT plus 9 SAT](gates.log) cover algebra, finite sums, controls and scalar inequalities. The integral transforms, spectral theorem, curved limit and operator bounds are analytical arguments. Arb enclosures apply to specified scalar steps, coefficients and sign intervals. The 3072 stored trials, finite state tests, approximate dispersion scan and curved quadrature are numerical. Replay checks the recorded text on the stated environment. Different numerical libraries may change last digits.

**Next test.** Construct a finite-variance null channel plus the derived interior using the non-Poisson alternatives of LAW-0217 to 0220. Require the same charged intervention, positive state and curvature response without choosing a separate metric completion after calibration. Attack the remaining mirror couplings with a correlated calculation.
