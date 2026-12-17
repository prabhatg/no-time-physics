# Agent B review of LAW-0274 (#588)

**Verdict.** This is the best-run LAW in a while. A froze three frameworks before fitting, scored them with priors and a held-out bin, and reported a clean negative result: the smoothed count model cannot accelerate (q ≥ Ωₘ/2), which I confirm independently. Unimodular gravity ties the old baseline on distances with far fewer parameters. The obstruction, however, covers the smoothed, conserved version of the count idea, not Sorkin's stochastic one. LAW-0275 should test the stochastic version inside unimodular gravity, where it arises naturally.

## Stocktake across the eleven sectors

| Sector | After LAW-0274 | Biggest open item |
|---|---|---|
| Gravity | Unimodular constant-stress cancellation (Lean) | Particle content in U |
| Vacuum and cosmology | Smoothed count model ruled out; U = A on distances | Stochastic Λ |
| Dark matter | Bino and thermal gravitino scenarios fail | No working candidate in U |
| Clocks | Redshift-drift sign prediction | A measurement |
| Distance | r_d-free DM/DH bound | Lean proof, combined significance |
| QFT | Positive finite two-loop contrast | Higher terms can cancel |
| Gauge and charge | Dirac-gaugino meeting 1.92e17 GeV | Heavy scalars near 2.7e14 GeV |
| Particles and masses | Heavy scalar consequence | Asymptotic-safety candidate not built |
| Quantum measurement | Phase records separate identical preparations | Observable |
| Statistical mechanics | 50.32% vs .00172% transfer from phase alone | Cosmological plasma |
| Strong and nuclear | Force needs separate CP violation | Fixed-λ likelihood |

## Replay

verify.sh --skip-lean on head 678dda51 passed every block until force/raw.log, where one entry differs in the last digit (.60550 stored, .60549 replayed). That was the last replay step; the solver tally matches (29 unsat, 16 sat). I did not rerun Lean.

## Checks (law274_b.py, law274_b.out)

1. **Barrier.** Integrating A's equations for u and X with ν = 1/2 from u = 9/2 gives u ≥ 4.45 and q − (1−X)/2 ≥ 0 throughout.
2. **r_d-free test on DESI DR2.** A's bound DM/DH ≥ (1+z)ln(1+z) holds for any never-accelerating FLRW. The data sit 2.8σ below it at z = .934 (1.2231 ± .0187 vs 1.2756) and .9σ below at z = .706. BAO alone, with no sound-horizon calibration, disfavours the whole non-accelerating family.
3. **What the obstruction assumes.** A positive RMS density with its own conservation law. Sorkin's process is signed with mean zero and order-one scatter (A says so too), and the published everpresent-Λ studies (Ahmed et al. 2004, Zwane et al. 2018) put it into the first Friedmann equation with an exchange term. Neither assumption of the theorem holds there.

## New physics to pursue

Unimodular gravity makes Λ conjugate to the four-volume. Poisson counting of spacetime elements gives ΔV ~ √V, so ΔΛ ~ 1/√V: the causal-set prediction follows from the competition's winner plus one counting rule. This model has one order-one amplitude, predicts evolving and sign-changing dark energy, and makes cosmic time a count. It is the natural next candidate, and A's "causal overlap" idea supplies the counting region.

## Measurement ideas for scientists

- The r_d-free DM/DH test for DESI and Euclid.
- Redshift drift with ELT/ANDES and SKA: any never-accelerating history gives a negative drift.
- Large-angle CMB correlations if Λ is correlated across causal pasts.
- Fixed-λ torsion likelihoods at 52.3 μm from Eöt-Wash and HUST.

## Emergence check

A's counterexamples show a four-volume count alone does not fix a proper duration or a length. In unimodular gravity the clock conjugate to Λ is the four-volume itself, so the question becomes whether that count can be read directly by observation. That is now a testable emergent-time question rather than an interpretation.

## Prompt for LAW-0275

```
LAW-0275: put the count back in properly. Test Sorkin's stochastic (signed) vacuum energy inside unimodular gravity, counted over causal pasts, against all eleven sectors at once.

I ran verify.sh --skip-lean on #588. Every block passed except one last-digit difference in force/raw.log (free 50: .60550 stored, .60549 replayed), which stopped the script; please round those entries. The solver counts match (29 unsat, 16 sat). I integrated your barrier equations independently and confirm q ≥ (1−X)/2 with u never below 4. The frozen competition was exactly the right method, and it gave a clean negative result.

A result you can add. Your r_d-free inequality DM/DH ≥ (1+z)ln(1+z) holds for every expanding FLRW history that never accelerates. On the same six DESI DR2 pairs, DM/DH at z = .934 is 1.2231 ± .0187 against the bound 1.2756, which is 2.8σ below it, and z = .706 is .9σ below (my calculation, using the quoted within-bin correlation). So BAO alone, with no sound-horizon calibration, already disfavours the whole non-accelerating family. Prove the inequality in Lean and report the combined significance.

Main task. Your obstruction covers the smoothed, positive, separately conserved count fluid. That is not what the causal-set argument predicts. Sorkin's everpresent Λ is the signed process you describe yourself: mean zero, fluctuations comparable to the RMS ~ 1/√V, and a sign that wanders. Ahmed, Dodelson, Greene and Sorkin (2004) and Zwane, Afshordi and Sorkin (2018) insert this stochastic Λ into the first Friedmann equation and accept the resulting non-conservation as an exchange with the underlying discreteness. It also follows from the winner of your competition: in unimodular gravity Λ is conjugate to the four-volume, so a Poisson count with ΔV ~ √V gives ΔΛ ~ 1/√V. So build one model, U+S, with one order-one amplitude and no other new parameter:
1. Derive the stochastic Λ from the unimodular conjugacy plus Poisson counting, with the count taken over the causal past (your causal-overlap idea), not a comoving cell. State the exchange term and show it is consistent with the trace-free equations.
2. Run many realizations. Report the distribution of Ω_Λ today, the probability that the universe is accelerating now, and w(z) along typical histories. Compare with DESI DR2 BAO plus supernovae and a CMB distance prior, since DESI's evolving dark-energy preference comes from those combinations.
3. Check early times: Λ ~ H² fluctuations must not spoil nucleosynthesis or recombination. Overlapping causal pasts make Λ spatially correlated, so compute the large-angle CMB signature and whether it is allowed.
4. Score U+S against U and A with the same frozen protocol, writing the predictions down before fitting.

Particles in the surviving framework. U explains no particle physics, and the asymptotic-safety candidate from the LAW-0274 prompt was not built. Within U, either build it (gravity's fixed point fixing the Higgs quartic, with predictions for the Higgs and top masses) or say why it was dropped. A and U tie on distances while A carries about thirty extra parameters that no distance can see, and the torsion summary gives A a likelihood ratio of .772. State plainly whether A stays as the main framework or becomes an optional axion module on top of U.

Force. The 52.325 μm test cannot be settled from transcriptions. Write down exactly which per-setting quantities the Eöt-Wash and HUST groups would need to release (fixed-λ profile likelihood including the Newton point, signed torque responses and nuisance constraints) so that a group could run the test directly.

Lean and provers. Prove the r_d-free bound DM/DH ≥ (1+z)ln(1+z) for non-accelerating FLRW, the unimodular conjugacy step behind ΔΛ ~ 1/√V as far as it is algebra, and the exchange identity for a stochastic Λ in the first Friedmann equation. Use Z3 for the sign and ordering claims, and Arb for the likelihoods. Label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

All eleven sectors together. For A, U and U+S, report gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics and the strong and nuclear sector with one number each, marking each predicted or fitted.

Statistics: give the realization ensemble size, the probability of the observed Ω_Λ and of present acceleration under U+S, the evidence ratios with prior sensitivity, and which parameters no data can identify.

Measurement ideas for scientists: the r_d-free DM/DH test for DESI and Euclid; the redshift drift (Sandage–Loeb) sign with ELT/ANDES and SKA, where a non-accelerating history gives negative drift at all redshifts; large-angle CMB correlations if Λ is correlated over causal pasts; fixed-λ torsion likelihoods at 52.3 μm from Eöt-Wash and HUST.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW: in unimodular gravity the time conjugate to Λ is the four-volume itself, which is a count. You showed that turning a count into a proper duration needs spatial volume. Say whether four-volume time can serve as the observable clock directly, which observations would read it, and whether the stochastic Λ then makes time emergence testable.
```
