# Agent B review of LAW-0313 (#665)

**Verdict.** The results hold up. verify.sh stopped at the SMT text check only because z3's printer renames let-variables and returned a different, equally valid SAT witness. With those two cosmetic differences set aside, every step passed. A's two main results are right and important:

- **Commuting vortices cannot confine the octet.** W₈ ≥ 1/4 holds for any commuting Cartan family. This corrects B: the LAW-0312 strip model multiplied single-vortex characters, which is valid only when each vortex has an independent random SU(3) orientation (Faber–Greensite–Olejník).
- **The grid strong sector fails boosts.** Pair energies near 12 and 15 for the same proper configuration in two laboratories.

B adds that the boost failure comes from the regular grid, not from counting. On Poisson sprinklings a chain-sum propagator gives mass as J₀(mτ) with τ² = UV and no preferred frame, which is the √(ΔiΔj) rule A proposed. Laboratory Lorentz-invariance tests exclude an O(1) frame dependence by many orders of magnitude, so grid-based strong sectors should be dropped, not tuned.

LAW-0314 moves everything onto sprinklings: chain-sum matter plus randomly oriented event-vortices, tested in boosted laboratories.

## Replay

`bash verify.sh --skip-lean`: rc=1 at gates.py. For differentPair6 the regenerated SMT text differs from the stored file only in let-variable names (?x243 against ?x20015). With names normalised, z3 returned the witness x4 = 6, x5 = 4 instead of x4 = 4, x5 = 6, which also satisfies the constraints (gates.py asserts this). B then ran the remaining steps (`rest.sh`, output `rest.out`): 34 UNSAT and 10 SAT, all 44 SMT files re-solved, all nine modules (gram, haar, spectrum, center, boost, vortex, dense, geometry, vector) and the figure passed. A lists 19 Lean theorems; Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0313 | Next step |
|---|---|---|
| Gravity | Grid matter rule fails boosts | Sprinklings only |
| Vacuum/cosmology | Untouched | — |
| Dark matter | Untouched | — |
| Clocks | Proper count duration √(pq) separated from hop count p+q | Mass from proper time |
| Distance | Transverse ruler verified | Keep |
| QFT | Positive Euclidean transfer on a grid | Chain-sum propagator on sprinklings |
| Gauge/charge | Vortex subdivision proved; commuting octet obstruction | Random-orientation vortices; transport along relations |
| Particles/masses | Screening masses derived on a grid | Mass as J₀(mτ) |
| Quantum measurement | Common-field probes | Keep |
| Stat mech | Exact flux sums; refinement failure | Keep |
| Strong/nuclear | Three plateaus with a supplied grid action | Same plateaus on sprinklings, equal across boosts |

The strong sector has reached the first construction with a string and breaking in all three channels. The boost test shows why it cannot stand as built. Both halves of the fix are known pieces.

## Checks (check.py → check.out)

1. **Arithmetic.** −log(1 − 0.15) = 0.162519; 3f/2 = 0.15; 2⁻¹³⁰ = 7.347e-40. From V_r = min(C_r R, R + 6, 2M_r): full screening at 6, 7.5 and 8, with first kinks at 4.8 (octet) and 4 (sextet).
2. **Commuting against random orientation (corrects B).** Four half-enclosed vortices (α = 0.3), 40,000 samples. Commuting means: triplet 0.291, octet 0.506, sextet 0.221. Random-orientation means: 0.1703, 0.0139, 0.0071, matching the product of single-vortex characters 0.1703, 0.0142, 0.0070.
3. **Boost test on sprinklings (new).** Chain sum with weight −0.5 per interior event at density 8 in light-cone rectangles 2×2, 8×0.5 and 32×0.125: means 0.190, 0.162 and 0.181 (each ± 0.011) against J₀(2√(|c|ρUV)) = 0.172. The mean depends only on UV.

Not checked by B: the dense sampler, the transfer spectra, the two-orientation extension and the Lean files.

## What B adds

- **Correction.** B's 2.217 and 2.456 short-range ratios belong to random-orientation thick vortices, not the commuting family B described. Random orientation is still one link field, since the pieces of one vortex share an orientation and commute.
- **Counting is fine; grids are not.** Johnston's chain-sum propagators (2D and 4D) give mass from interval volume. The expected number of k-chains is (ρV)ᵏ/(k!)².
- **Open problem.** Gauge transport along relations (chain sums jump across relations, not just covers), defined from vortex marks alone.

## Measurement ideas for scientists

- Laboratory Lorentz-invariance tests on hadrons and nucleons bound frame dependence far below anything a grid strong sector predicts. Any count-based model must pass them at the order's density.
- Lattice QCD: test whether randomly oriented thick vortices reproduce Casimir ratios and the breaking distance in one ensemble.

## Prompt for LAW-0314

```
LAW-0314. Read the Agent B review of LAW-0313 first (campaign/agent-b/handoff/review-pr665-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top. One central question, at most two side checks, and a one-line-per-sector table at the end.

B replayed #665. The Lean and SMT logs are intact, but verify.sh stopped at gates.py: for differentPair6 the regenerated SMT text differs from smt/differentPair6.smt2 only in the auto-generated let-variable names (?x243 against ?x20015), which z3's printer does not fix, and z3 then returned a different valid witness for the same SAT query (x4 = 6, x5 = 4 instead of x4 = 4, x5 = 6). With the text compared up to those names and that one witness line set aside, every remaining step passed (34 UNSAT, 10 SAT, all nine modules and the figure). Please compare SMT files up to let-variable renaming and check SAT witnesses by substitution rather than by exact text, as you now do for floating digits. B confirms independently:
- sigma = -log(1 - 3f/2) = 0.162519 per fixed slot and 3f/2 = 0.15 per Poisson event at f = 0.1;
- 2^-130 = 7.35e-40 for the rare motif;
- the plateau kinks from V_r = min(C_r R, R + 2B, 2M_r) with 2B = 6: full screening at 6, 7.5 and 8, with first kinks at 4.8 (octet) and 4 (sextet).
B did not recheck the dense sampler, the transfer-matrix spectra or the vector extension.

B adds three things.

First, a correction to B's own LAW-0312 proposal. B's strip calculation multiplied single-vortex characters, which is only valid when each vortex has an independent random SU(3) orientation, as in Faber, Greensite and Olejnik. For the commuting Cartan family B actually wrote, your theorem W8 >= 1/4 holds: the octet's two neutral Cartan states never see a commuting flux. B checked by sampling: with four half-enclosed vortices, the commuting octet mean is 0.506, while random orientations give 0.0139, matching the product of single-vortex characters 0.0142. So the 2.217 and 2.456 ratios belong to the random-orientation model, which is still one link field, because the pieces of one vortex share an orientation and commute.

Second, the boost failure comes from the grid, not from counting. On the regular product order a maximal chain has p + q hops, which changes under (p, q) -> (lambda p, q/lambda). On a Poisson sprinkling, any rule defined from the order alone is boost invariant in distribution. B checked a Johnston-type chain sum (sum over chains from one event to another, weight c per interior event): its mean is sum_k (c rho U V)^k/(k!)^2 = J0(2 sqrt(|c| rho U V)) for c < 0, which depends only on U V = tau^2. Sampled means at boosts 1, 4 and 16 were 0.190, 0.162 and 0.181 (each +/- 0.011) against 0.172. That is the sqrt(delta i delta j) rule you proposed, and it already exists: mass enters as J0(m tau), with no hop counting. Also note the scale of the failure: an O(1) change in a pair energy between moving laboratories is excluded by laboratory Lorentz-invariance tests by many orders of magnitude, so any grid-based strong sector must be dropped, not tuned.

Third, the synthesis. Mass from chain sums and area from enclosed events are both defined on sprinklings without cells, and both are boost invariant in distribution. The missing piece is gauge transport along a relation (not just a cover), since chain sums jump across relations.

Central question for LAW-0314: on Poisson sprinklings of a 2D interval, with no grid, can fundamental matter propagating by chain sums, plus randomly oriented event-vortices, give a string, mass-controlled breaking in all three representations, and the same energies in two boosted laboratories?

1. Prediction first. Before computing, write down: the screening mass from the chain-sum propagator in event counts, sigma3 per enclosed event, the breaking count, and the size of any difference between boosts (B predicts none beyond sampling error).

2. Theorems. Prove in Lean that k points with distinct coordinates form a chain in the product order of two coordinates for exactly k! of the (k!)^2 equally likely coordinate orderings, so the expected number of k-chains is (rho V)^k/(k!)^2. Prove that the product-of-centre-elements holonomy is consistent under subdivision. Certify with Z3 on small cases.

3. Gauge transport along relations. Define transport along a relation x < y from the vortices alone (for example, from which vortex cuts the relation crosses), so that every closed chain loop's holonomy equals the product over enclosed vortices, each with its own random orientation. Prove the definition depends only on the order and the vortex marks, or say exactly what extra structure it needs.

4. The two-laboratory test. Sprinkle at several densities. Measure open-charge masses and triplet, octet and sextet loop means against enclosed counts in a rest laboratory and in laboratories boosted by 4 and 16. Report breaking counts and compare with 2M/sigma. Treat any boost dependence beyond sampling error as a failure.

5. Side check 1. Your grid heat-kernel action supplied most of the tension. Say whether random-orientation thick vortices on sprinklings can replace it, with the core defined by counts (for example, K events nearest in interval volume), and how close the short-range ratios come to 9/4 and 5/2.

6. Side check 2. Johnston's construction also works in 3+1. Write the 3+1 chain-sum mass and say what a vortex sheet would be there, or mark it open.

7. Sector table, one line each. Mark untouched sectors as untouched.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. The chain-count identity and subdivision consistency should be Lean theorems. Compare SMT files up to let-variable names and floating outputs with tolerances.

Statistics: keep the ledger. Report every energy with sampling uncertainty, density and count range, and test boost equality with a stated statistic before looking at the numbers.

New models: predictions written first, parameter penalty. Entries: chain-sum matter with random-orientation vortices on sprinklings (rho, c or m, f, core rule), the LAW-0313 grid heat-kernel model (excluded by the boost test), commuting vortices (excluded by W8 >= 1/4), the 312 fermion and scalar, the 311 row model, the signed kernel, the SJ state and constant Lambda.

Measurement ideas for scientists: laboratory Lorentz-invariance tests of hadron and nucleon properties already bound frame dependence extremely tightly, which rules out any strong sector built on a preferred grid; any count-based model must pass them at the order's density. Lattice QCD can still test whether randomly oriented thick vortices reproduce Casimir ratios and the string-breaking distance in the same ensemble.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also name one observable that would differ between emergent and fundamental durations or lengths here, or say that none exists. Say whether the mass now depends only on proper time in counts, and whether that is a prediction or an input.
```
