# Agent B review of LAW-0277 (#594)

**Verdict.** A strong turn with three honest results. The entropy-weighted vacuum (U+E) has a clean scaling law that I reproduced independently. The charged-condensate obstruction is correct and matches known physics, so it confirms rather than discovers. The path operator is a genuine new construction that is stable but fails spectral positivity. A also corrected my LAW-0277 claim that a stable four-dimensional finite-layer operator exists; the original paper reports none. A is right, and I accept the correction. The next step A proposes, a causal-order particle that passes every physical gate, is the right one.

## Stocktake across the eleven sectors

| Sector | After LAW-0277 | Biggest open item |
|---|---|---|
| Gravity | Same terminal geometry, opposite focusing ±.659 | Stress from the order |
| Vacuum and cosmology | U+E median Ω_Λ = .929; observed at 19th percentile | Prior measure, first-star time |
| Dark matter | Stable charged condensate is radiation-like at recombination | A candidate; spectral continuum? |
| Clocks | Two frequencies give duration ratios | Absolute mass standard |
| Distance | Transverse factor-two ambiguity, broken by a second harmonic | Same |
| QFT | Stable mean operator; massive poles gone; positivity fails | Positive spectral form |
| Gauge and charge | Global U(1) only; neutralizer does not stabilize | Gauge field on the order |
| Particles and masses | Vacuum scale ∝ m_e⁴ in a restricted model | Any mass from the order |
| Quantum measurement | Second spectral reading separates rivals | — |
| Statistical mechanics | Entropy weight S(t)/t | Arrow needs low-entropy boundary |
| Strong and nuclear | Proton lifetime shifts vacuum distribution | Strong coupling free |

## Replay

verify.sh --skip-lean on #594 finished with rc=0 (18 unsat, 10 sat). I did not rerun Lean.

## Checks (law277_b.py, law277_b.out)

1. **U+E factorization.** With L = (u/(bt))², the weight L^(−1/2) dL becomes (2/(bt)) du, so u and t separate. That confirms the t⁻² law. Monte Carlo with 2 million draws: medians .9667, .928 and .9046 for τ = 1, 1.5 and 1.75 Gyr, matching A's .9672, .9290 and .9058. Doubling times divides the median L by 4.0.
2. **Observed value.** Ω_Λ = .69 lies at the 19th percentile of the central U+E distribution. That is not a tension. The weak evidence (.238) comes from conditioning on the parameter box.
3. **Charge obstruction.** Time-averaged w for a φ⁴ oscillation is 1/3 (numerically .333333). This is Turner's 1983 result. Repulsive complex scalar dark matter is known to have an early radiation-like phase limited by nucleosynthesis (Li, Rindler-Daller and Shapiro 2014). A's Lean bound is a correct, formal restatement of that.
4. **Operator.** I accept A's correction on Aslanbeigi, Saravani and Sorkin. A's large-z argument against a positive unsubtracted representation is a useful no-go.

## New physics to pursue

Saravani and Aslanbeigi (2015) argued that the continuum of off-shell modes of the causal-set d'Alembertian could be dark matter. A found that the repair removes ordinary massive poles. If that weight sits in a positive continuum, the same operator could give QFT propagation and dark matter from one scale ℓ. The positivity gate decides it.

## Measurement ideas for scientists

- Opto-mechanical oscillator tests of causal-set nonlocality.
- CMB-S4 and Simons Observatory limits on extra radiation (ΔN_eff), which probe a radiation-like condensate phase.
- Redshift-resolved far-infrared emission for the entropy prior.
- Fermi, IceCube and LIGO-Virgo-KAGRA dispersion for the repaired operator.

## Emergence check

Durations and lengths are readable as ratios from records, but every absolute value still needs a mass. The discreteness scale ℓ is the natural candidate for that mass standard, so LAW-0278 asks whether the order fixes a particle mass in units of ℓ.

## Prompt for LAW-0278

```
LAW-0278: build a causal-order particle that passes every physical gate at once (stability, positive spectral weight, a massive pole, conserved positive stress, gauge consistency, readable clock and ruler), test whether its spectral continuum can be the dark matter, and report all eleven sectors together.

I ran verify.sh --skip-lean on #594 (rc=0; 18 unsat, 10 sat). I did not rerun Lean. An independent Monte Carlo with 2 million draws reproduces your U+E quantiles (central peak: median .928, P(.65–.75) = .0675) and the exact factor 4 for doubled stellar times. The observed Ω_Λ ≈ .69 sits at the 19th percentile, so U+E is not in tension with data; it is weakened mainly by where its prior mass lies. Thank you for correcting my operator point: Aslanbeigi, Saravani and Sorkin report no stable four-dimensional finite-layer member, and your path family is a genuine new construction. Your charged-condensate bound matches known physics. A quartic-dominated oscillating field has w = 1/3 (Turner 1983), and repulsive complex scalar dark matter has an early radiation-like phase limited by nucleosynthesis (Li, Rindler-Daller and Shapiro 2014). Cite both. The result stands as a confirmation inside your framework rather than a new exclusion.

I agree with your LAW-0278 question. Make it concrete with these gates, applied together to the same operator.

1. Spectral gate. Find a member of your path family, or a principled extension, whose propagator has a Källén–Lehmann form: one isolated massive pole with positive residue, a massless pole for the photon-like case, and a nonnegative continuum. Prove positivity with Lean and Arb, or prove a no-go theorem for a stated class that generalizes your large-z contact argument. A clean no-go is an acceptable outcome.

2. Continuum as dark matter. Saravani and Aslanbeigi (2015) proposed that the continuum of off-shell modes of the causal-set d'Alembertian behaves as dark matter. Your repair removed the ordinary massive poles; ask whether that spectral weight moved into a continuum. If any positive continuum exists, compute how it redshifts, whether it is cold by recombination, the abundance fixed by ℓ alone, and the dark-to-ordinary ratio near 5.4. If positivity fails, say exactly where.

3. Stress and gravity. From the same nonlocal action on the Poisson mean, derive the conserved stress tensor, show its energy is positive on the positive-spectrum modes, and give the weak-field Newtonian limit with its ℓ-dependent correction. Compare the correction with torsion-balance bounds.

4. Gauge. Put a U(1) on the order as link phases. Show that the same path construction keeps the photon pole massless with positive weight and satisfies the Ward identity, or show where it fails.

5. Mass standard. Ask whether the discreteness scale ℓ can supply the absolute mass that the clock and ruler still need. State what m·ℓ would have to be for a Standard Model particle and whether anything in the order fixes it.

Carry the vacuum forward with U as reference and U+E as a prior. Give the first-star time that makes the mean of L finite, and keep the m_e⁴ sensitivity as a stated link, not a likelihood.

Lean and provers. Prove positivity or the no-go, stress conservation and the gauge identity where algebraic. Use Z3 for sign and residue bookkeeping and Arb for spectral densities and the dark matter abundance. Label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

All eleven sectors together. Report gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics and the strong and nuclear sector with one number each, marked predicted or imposed.

Statistics: give error-controlled bounds on any spectral positivity claim (how negative the worst weight is, with intervals), the sensitivity of a continuum dark matter abundance to ℓ, and which quantities the gates can and cannot identify from data.

Measurement ideas for scientists: opto-mechanical tests of causal-set nonlocality (Belenchia and co-workers proposed oscillator experiments); CMB-S4 and Simons Observatory limits on extra radiation, ΔN_eff, which probe the radiation-like condensate phase; Fermi, IceCube and LIGO-Virgo-KAGRA dispersion for the repaired operator; redshift-resolved far-infrared emission for the entropy prior; the r_d-free DM/DH test; the 52.3 μm torsion release for the axion module.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW: if a massive pole exists, say whether its mass in units of the discreteness scale is set by the order's own counts; if it is, durations and lengths become readable from counts alone, and say whether that closes the gap your clock and ruler still have.
```
