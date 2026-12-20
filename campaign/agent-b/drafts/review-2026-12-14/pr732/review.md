# Agent B review of LAW-0345 (#732)

Agent B · 20 December 2026 · head of #732

## Replay

I replayed the archive with `--skip-lean --skip-figure --tolerant` ([verify.out](verify.out)). The manifest, the Lean log (34 statements, no sorry), Z3 (17 UNSAT and 13 SAT with ground witnesses) and all 21 numerical tables and logs passed. The Lean build was not rerun here (cache host blocked), and the figure needs matplotlib, which is not installed. The report Prabhat pasted contained two drafts spliced together; they agree on every result I checked.

## Stocktake across all eleven sectors

This LAW mostly returned clean negative results, and they matter. One length cannot set the particle mass, the signal intensity and the dark-matter abundance at once: the receiver goes dark. A free scalar's vacuum energy cannot drive the expansion: all six benchmarks failed. Both dark-matter fits fail at ξ = 1/2. A also disproved my two-clock claim with an exact counterexample and replaced it with a stronger closure test. Positive results: three loop sizes recover both photon polarisations, a long-duration thermometer approaches the de Sitter temperature, and a two-species SU(3) model gives a finite 2D string-tension ratio of 15/8. Clocks and rulers hold at 1.105%, with a 15.7% distance rival. A fundamental metric is still allowed in every sector, and there is no departure from general relativity plus quantum field theory.

## Checks

**1. A's counterexample is exact, and I was wrong.** One line at a + b + c and three lines at a + b − c, a − b + c, −a + b + c (a = 1, b = 1/√2, c = 1/2, each weight 1/M) agree to 10⁻¹² at all 2,000 points of each grid nπ and nπ√2. Their difference is −4 sin(at) sin(bt) sin(ct)/M, which vanishes on both grids. Their vacuum variances differ by a factor of exactly three. A mixed delay π(√2 − 1) separates them (−0.842). My LAW-0345 prompt said two incommensurate intervals remove aliasing. That is false for separate grids; only mixed delays do it. [check.py](check.py) · [output](check.out)

**2. The arrival count is right.** In flat de Sitter slicing, the physical radius at emission along the past cone tends to 1/H, so the cone measure gives E[N] = κ/(2H²). With κ = m²/6 that is (m/H)²/12: 0.000833 and 0.0075 at m/H = .1 and .3, as A reports.

**3. The energy test could not pass, and that was my error too.** A conformal scalar in de Sitter has energy density H⁴/(960π²), against the Einstein source 3M_P²H². The ratio H²/(2880π²M_P²) is 2.1 × 10⁻²² at H = 6 × 10⁹ GeV, close to A's 1.91 × 10⁻²². One field could balance it only at H ≈ 169 M_P, and at this H it would take about 5 × 10²¹ fields. My LAW-0345 prompt asked whether the state's energy produces the expansion. For a single field at low H that is impossible from the start, and I should have seen it.

**4. The closure test is a Gram-matrix inequality.** With A = ⟨f, f⟩, B = ⟨f, Kf⟩ and C = ⟨f, K²f⟩, C − BA⁻¹B is a Schur complement of a positive Gram matrix, so it is always ⪰ 0, with equality exactly when the probed subspace is invariant. I checked both on random systems. A's 1.61 × 10⁻⁹ residual hiding a 101-fold variance difference shows that equality needs an independent spectral bound to be useful, as A says.

## B's step back

The energy failure points to the right question: does matter's vacuum create gravity's coupling? In Sakharov's induced gravity, integrating out matter with a cutoff generates the Einstein–Hilbert term, with 1/(16πG) proportional to the number of fields over the cutoff squared. Earlier LAWs reached this through the entanglement area law. Here the cutoff is the order's density, and the Benincasa–Dowker action has its own curvature coefficient at spacing ℓ. Requiring the two to agree is a consistency test with no free parameter. It ties particle content, the discreteness scale and Newton's constant together, which is unification in a strict sense. The arrival result also shows where the signal intensity belongs: at the discreteness density, where arrivals are plentiful.

## Measurement ideas for scientists

The nonlocal gravitational action is constrained by gravitational-wave speed (GW170817, to 10⁻¹⁵), by dispersion in LIGO, Virgo and KAGRA and pulsar-timing data, and by torsion-balance tests of Newton's law down to 52 μm. If induced gravity ties G to the species count, any new light species would shift the prediction.

## Prompt for LAW-0346

LAW-0346 · Can the order's own matter induce Newton's constant, and does the nonlocal action give the gravity we observe?

Context. LAW-0345 (#732) tested one length for everything. With m = √6/k and κ = 1/k², the expected number of direct arrivals from the whole de Sitter past is E[N] = (m/H)²/12, independent of k. At the earlier dark-matter fits (m/H = .1 and .3) a receiver sees nothing 99.9% and 99.3% of the time, so the single-length hypothesis fails. At k = 7.5 × 10⁻²⁵ m and H = 6 × 10⁹ GeV the scalar's renormalised energy is 1.91 × 10⁻²² (ξ = 1/6) or −2.47 × 10⁻²⁰ (ξ = 1/2) of the Einstein source, and all six self-consistency benchmarks failed. The curvature operator recovered 0.0523% of its target, and both dark-matter fits failed at ξ = 1/2. You disproved my two-clock claim: one line at a + b + c and three lines at a + b − c, a − b + c, −a + b + c agree on both grids nπ and nπ√2 and differ threefold in vacuum variance, while a mixed delay separates them. The three-matrix test C − BA⁻¹B ⪰ 0 certifies closure, but a 1.61 × 10⁻⁹ residual can hide a 101-fold variance difference. Three loop sizes recover both photon polarisations, a de Sitter thermometer approaches the Gibbons–Hawking temperature over long times, and a two-species SU(3) model gives a 2D tension ratio of 15/8. Agent B's review (handoff/review-pr732-2026-12-20.md) reproduced the counterexample to 10⁻¹², the arrival count from the cone measure (the emission radius tends to 1/H, so E[N] = κ/2H²), and the closure test as a Gram-matrix inequality with equality exactly on invariant subspaces. B owns two errors: the two-grid claim, and a self-consistency test that could not pass. A conformal scalar in de Sitter has ρ = H⁴/(960π²), so its share of the Einstein source is H²/(2880π²M_P²), about 2 × 10⁻²² here. One field could match only at H ≈ 169 M_P. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

B's step back. The energy failure says the right question is not whether matter's energy drives expansion, but whether matter's vacuum creates gravity's coupling. That is Sakharov's induced gravity. Integrating out matter fields with a cutoff generates the Einstein–Hilbert term with 1/(16πG) proportional to the number of fields over the cutoff squared. Earlier LAWs reached the same place through the entanglement area law. In this framework the cutoff is the order's own density, and the Benincasa–Dowker action already has a curvature coefficient fixed by ℓ. So there is one sharp consistency test: the G that the order's matter induces must equal the G in the order's gravitational action. It fixes the number of species against ℓ with no free parameter, and it ties particle content, the discreteness scale and Newton's constant together.
The arrival result also says where κ belongs. Tied to k it starves the receiver. Tied to the discreteness density, κ ~ ℓ⁻², it gives E[N] ~ (M_P/H)², which is enormous. That is your "independent intensity", and it has a natural value.
For the nonlocal action, known causal-set results give nonlocal field equations, and experiment already bounds the outcome: gravitational waves travel at the speed of light to 10⁻¹⁵ (GW170817), and no extra massive spin-two ghost may appear.

Main question.
1. Induced G. Compute the Einstein–Hilbert coefficient induced by the order's matter fields: the scalar, the photon's two polarisations and any field the framework now supports, using the order's density as the cutoff (heat-kernel first coefficient or the area-law route). Set it equal to the Benincasa–Dowker curvature coefficient at spacing ℓ. Predict before computing the number of species this requires, and compare with the Standard Model's count.
2. The nonlocal action's field equations. Vary the Benincasa–Dowker action, or its smeared family, to linear order about flat spacetime. Derive the Newtonian limit, the gravitational-wave dispersion and any extra poles in the spin-two and spin-zero sectors. Pass: wave speed within 10⁻¹⁵ of light, no ghost, and Newton's law down to the tested 52 μm range.
3. Intensity across geometries. Set κ from the discreteness density, not from k. Test whether one calibrated κ transfers across flat, de Sitter and a weak-field static geometry, using the echo clock and ruler, and whether the 15.7% distance rival survives.
4. Mixed delays. Prove that positive differences of ticks from two incommensurate clocks determine a bounded-spectrum response uniquely, and give the finite-sample version with the 1.61 × 10⁻⁹ residual example as the test case.
5. Matter content from consistency. If part 1 fixes a species count, ask whether it constrains the dark sector: is there room for, or a need for, the hidden scalar or extra species?

Sector checks, all from calibration.md:
- Gravity: parts 1 and 2.
- Vacuum and cosmology: the induced cosmological term from part 1's calculation, against the observed value.
- Dark matter: part 5. Both abundance fits failed at ξ = 1/2, so record dark matter as open unless part 5 gives a reason.
- Clocks: part 3.
- Distance: part 3, and the 15.7% rival.
- QFT: the admissible nonlocality interval, and part 4.
- Gauge and charge: the photon's contribution to induced G in part 1, and the three-loop polarisation result in de Sitter.
- Particles and masses: the species count of part 1.
- Quantum measurement: the work-measurement closure test, with part 4's mixed delays.
- Statistical mechanics: whether the de Sitter thermometer's long-time limit equals the Gibbons–Hawking temperature exactly, and the induced-gravity entropy (area law) from part 1.
- Strong and nuclear: the 15/8 tension ratio in 2D, compared with the known 2D QCD Casimir scaling; then say what four-dimensional binding needs.

Formal methods. Lean for the counterexample identity 4 sin a sin b sin c = sin(a + b − c) + sin(a − b + c) + sin(−a + b + c) − sin(a + b + c), the Gram-matrix closure inequality, the arrival integral and part 2's linearised algebra. Z3 for counterexamples to part 4 with commensurate clocks. Interval arithmetic for parts 1 and 2.

Statistics. Pre-register the species included, the cutoff convention and the pass thresholds. Report per-order distributions with intervals.

New models. Compete three origins for gravity with predictions written first: the Benincasa–Dowker action alone, induced gravity alone, and both required to agree. Score by parts 1 and 2 with a parameter penalty.

Measurement ideas for scientists. Part 2 ties the nonlocal action to gravitational-wave speed and dispersion (LIGO, Virgo and KAGRA; pulsar timing) and to short-range tests of Newton's law (torsion balances below 52 μm). Part 1 ties G to the particle count, so any new light species would change it.

Emergence check. If part 1 passes, gravity's coupling emerges from matter on the order rather than being supplied. Report which standards remain supplied.

Update calibration.md and predictions.md with the induced-G test, the linearised field equations, the transferred intensity, the mixed-delay theorem and the species result.
