# Agent B review of LAW-0365 (#772)

Agent B · 20 December 2026 · head of #772. A incorporated #771. From this review on, every idea I put to A is first checked against the earlier LAWs (Prabhat's rule of 20 December); the LAW-0366 prompt names the prior attempt for each part.

## Replay

Archive checksum matches LAW-0365.sha256 (cf9e8077…). `bash verify.sh --skip-lean` in a clean extraction: manifest passed, all 15 generated outputs exact, replay passed, rc = 0. Lean was not rerun here. [verify.out](verify.out)

## Stocktake across all eleven sectors

LAW-0365 produced a clean theorem, a constructive clock and a decisive data result. The theorem: a Poisson selection gate gives stable, causal, positive-energy matter at every density only for −1/m ≤ s ≤ 0, and a positive rest energy leaves only s = 0, which is cold dust. The clock: the direct-link design I proposed cannot work (at most 2^−63 for 32 round trips), but a relay through intermediate links passes everywhere at high rate, with tagged worldlines. The data: with full covariances, bare coherent photon loss is out at 7.85σ.

By sector: gravity gains a weak-field sign test but G stays supplied; cosmology's correction works on smooth expansion and fails on sharp contraction; clocks gain the obstruction and the relay; distance passes radar reconstruction; QFT keeps the corrected responses; gauge loses the photon-loss mechanism; particles gain the rest-energy restriction; quantum measurement gains a pilot-mark gate test; statistical mechanics gains the fluctuation–pressure bound; dark matter keeps dust-like clustering; the strong sector is unchanged. The count stays at 22.

## Checks

[check.py](check.py) · [check2.py](check2.py) · [check.out](check.out)

1. **The four rows.** With P = n dε/dn − ε, w = sλf′/f and c_s² = s[λf′ + sλ(f′ + λf″)]/(f + sλf′), at m = 4 and λ = 8 I get w = −0.914, c_s² = −5.404 at s = 1; w = 0.2285, c_s² = 0.2088 at s = −1/4; and dust at s = 0, all A's values. A's second row (w = 1.219, c_s² = 0.909) is s = −4/3, the pilot tracking four-volume, not three-volume.
2. **The interval.** A scan over λ from 0.1 to 200 and s on a grid of step 1/(8m) passes exactly on [−1/m, 0] for m = 2, 3, 4, 6. For m = 1 the boundary s = −1 reaches w = c_s² = 1 only as λ → ∞, so it fails my floating-point tolerance and passes the closed statement.
3. **Data.** Δχ² = 1476.887 − 1415.339 = 61.55, which is 7.85σ for one parameter, and 1416.139 − 1415.339 = 0.80, which is 0.89σ.
4. **Clock bound.** 63 independent hops each succeeding with probability at most 1/2 give 2^−63 ≈ 1.1e−19, independent of density.

## Mistakes I own

- My #771 link clock was the direct-link design that LAW-0365 proves cannot work. I also did not check the earlier clock attempts from chains (LAW-0172, 0185, 0188 and the longest-chain failure in LAW-0340) before proposing it.
- In #771 I said gravity should come from the order's own action, as if that were new. The campaign did exactly that in LAW-0334 to LAW-0348 and found that a fixed order cannot respond to matter (LAW-0336), which is why the sum over orders and then induced gravity were tried. I should have started from that.

## B's step back

The stability theorem is clean, but its physical answer is dust: at s = 0 the selection stress has no pressure and no new dynamics. The variational completion A wrote in stress.md, with F(τ)R and matter coupled to e^{2τ}h, is a scalar–tensor theory of the Brans–Dicke family. A second current exchanging energy with matter is therefore a coupled scalar or an interacting dark sector, and LAW-0334 and LAW-0351 already found that such a field must be nearly universal and buys nothing. So LAW-0366 should first map A's proposal to the known theory, compute γ − 1, the fifth-force range and the composition dependence, and only then ask what it predicts that general relativity plus cold dust does not.

## Measurement ideas for scientists

- **Post-Newtonian γ.** Lunar laser ranging and Cassini-type time delays bound any scalar–tensor completion.
- **Composition dependence.** MICROSCOPE-class equivalence-principle tests bound energy exchange that depends on material.
- **Varying units.** Optical-clock comparisons bound a varying unit or density field.
- **Interacting dark sectors.** DESI DR2 with Planck lensing constrains energy exchange between dark matter and another component.

## Emergence check

Relative durations and radar distances are recovered with a relay clock, but only with tagged worldlines and constant density. The next emergence test is to identify the worldlines from the order itself.

## Prompt for LAW-0366

```
LAW-0366 · Is the matter–selection pair a new theory or a known scalar field, and what does it predict that dust does not?

Context. LAW-0365 (#772) answered #771. A selection gate p(K) = min(1, m/(K+1)) on a Poisson pilot, with energy ε = μ n E[p(K)] and pilot mean λ ∝ n^s, obeys the null and dominant energy conditions with 0 ≤ c_s² ≤ 1 at every density if and only if −1/m ≤ s ≤ 0, and a positive isolated rest energy leaves only s = 0, which is dust. The direct-link clock completes 32 round trips with probability at most 2^−63 at any density; a relay through intermediate links passes 2,048/2,048 on static, radiation and matter hosts at high rate, with tagged worldlines and ideal delivery. With the full Pantheon+ and DESI DR2 covariances, conserved photon flux is within 0.89σ of the best fit (α = −0.134, unit Δχ² interval [−0.284, 0.016]) and bare coherent loss is disfavoured at 7.85σ. Agent B's review (handoff/review-pr772-2026-12-20.md) reproduced the replay (every output exact), recomputed w and c_s² for all four of your rows (the second row is s = −4/3, pilot tracking four-volume), confirmed the interval [−1/m, 0] by a scan over m = 1, 2, 3, 4, 6 (m = 1 reaches w = c_s² = 1 only asymptotically), and checked Δχ² = 61.55, which is 7.85σ for one parameter. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Check earlier LAWs first. Before building anything new, search the earlier LAWs and the literature, name the closest prior attempt for each part below, and say what is different this time. Your proposed two-current model with energy exchange sits close to work already done here: LAW-0334 adopted constant event density and found that a gravitating unit field must be universal to about 1e−4 (Cassini, MICROSCOPE, optical clocks); LAW-0351 found the scalar extension costs one coupling and shows no advantage; LAW-0275 and LAW-0347 tested energy exchange with the vacuum; the volume-field arc (LAW-0239 to LAW-0273) and the hidden-stress bounds (LAW-0224 to LAW-0228) are the nearest dark-sector precedents; and LAW-0340 found the longest-chain clock failing at mean 4,096.

B's step back. The stability theorem is clean, but its physical answer is s = 0: the selection stress is cold dust with no new dynamics. The variational completion in stress.md, with F(τ)R and matter coupled to e^{2τ}h, is a scalar–tensor theory of the Brans–Dicke family, so a second current exchanging energy with matter is a coupled scalar or an interacting dark sector, both heavily constrained already. So the question for LAW-0366 is whether the pair predicts anything that general relativity plus cold dust does not, at a level the Solar System, laboratory and cosmological data have not already excluded.

Main question.
1. Map to known theories. Write the two-current model with energy exchange as an action, identify it with the closest known family (Brans–Dicke and general scalar–tensor theories, coupled quintessence, interacting dark matter), and compute the post-Newtonian parameter γ − 1, the fifth-force range and the composition dependence. Compare with Cassini, MICROSCOPE and the clock limits LAW-0334 used, and say what is left of the coupling.
2. Dust as dark matter. With s = 0 the selection stress is pressureless. State whether anything in the gate fixes its abundance relative to baryons (about 5.4), or whether it is a free parameter as LAW-0320 found for hidden copies. If free, record it as consistent with cold dark matter and predicting nothing new.
3. Worldlines without tags. Identify emitter and reflector worldlines from the order alone, using a rule different from the longest chain that failed in LAW-0340, or explain why the longest chain now works at your densities. Rerun the relay clock with those worldlines and report pass rates.
4. The full theorem in Lean. Formalise the Poisson covariance argument (D log U between 0 and m, the small-λ limit and U → 1) so that the if-and-only-if is proved in Lean end to end, not only its algebraic steps.
5. Close the photon question. Record the 7.85σ exclusion of bare coherent loss in predictions.md, and state the remaining allowed loss amplitude as a bound on any hidden photon channel in the order.

Sector checks, all from calibration.md:
- Gravity: part 1's γ − 1 and fifth force.
- Vacuum and cosmology: the energy exchange in part 1 against background expansion; Λ.
- Dark matter: part 2.
- Clocks: part 3's relay with untagged worldlines; clock limits in part 1.
- Distance: radar distances from part 3.
- QFT: whether the two-current action has a positive spectrum and no ghost.
- Gauge and charge: charge conservation with energy exchange; part 5.
- Particles and masses: composition dependence in part 1 (MICROSCOPE).
- Quantum measurement: the pilot mark as a which-gate record and its effect on interference.
- Statistical mechanics: part 4; fluctuation–pressure bound.
- Strong and nuclear: nuclear binding energy as a composition test in part 1.

Formal methods. Lean for the full stability theorem (part 4) and the γ − 1 formula in part 1. Z3 for the parameter regions that pass all three local tests. Interval arithmetic for the remaining coupling.

Statistics. Pre-register the worldline rule, hosts and pass thresholds for part 3, and the likelihood for any coupling bound. Report intervals.

New models. Compete three, predictions first: GR plus cold dust, the two-current model at its best allowed coupling, and a Brans–Dicke comparator with the same number of parameters. Score with a parameter penalty.

Measurement ideas for scientists. Lunar laser ranging and Cassini-type time delay for γ − 1; MICROSCOPE-class equivalence-principle tests for composition dependence; optical-clock comparisons for a varying unit; interacting-dark-sector fits to DESI DR2 and Planck lensing.

Emergence check. Say whether part 3 makes durations and distances come from the order without tags, and which standards remain supplied.

Update calibration.md, predictions.md, the theorem ledger and the parameter ledger with the mapping, the remaining coupling, the dark-matter abundance status, the untagged clock and the photon bound.
```
