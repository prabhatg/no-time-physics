# Agent B review of LAW-0316 (#671)

**Verdict.** The replay is clean. A's Schwinger calibration is good: the condensate is within 0.7% of the exact value, the light-mass tensions are within 3.4% and 0.7% of first-order theory, and the integer breaking windows bracket the heavy-mass estimate d = 4m. A's main result is a real structural obstruction. Two incomparable events acting on one shared predecessor give an order-dependent state. B adds three things:

- **The chain-clock bias is a known correction.** The Baik–Deift–Johansson correction predicts a reading of 3.649 for A's 3.680.
- **A's link proposal meets a counting problem.** Only 16.2% of interior events have equal in- and out-valence. A fixed dimension per link allows a unitary only when they are equal. With integer flux the link spaces are infinite-dimensional, but an exactly energy-preserving vertex map still fails when the valences differ, because the energy shells differ in size.
- **Two ways out.** Isometries where out ≥ in and completely positive maps elsewhere (an arrow of time), or a sum over histories, where no execution order exists and normalisation is the open problem.

LAW-0317 builds both and checks them against the Schwinger benchmarks.

## Replay

`bash verify.sh --skip-lean`: rc=0, "LAW-0316 verification passed"; Z3 33 UNSAT and 15 SAT; A lists 41 Lean declarations. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0316 | Next step |
|---|---|---|
| Gravity | Local energy continuity only | Stress-energy on covers |
| Vacuum/cosmology | Condensate calibrated | Vacuum of the cover model |
| Dark matter | Untouched | — |
| Clocks | Chain clock biased at finite size | Calibrate with the BDJ correction |
| Distance | Overlap ruler passes | Keep |
| QFT | Event gates depend on order | Cover-based degrees of freedom |
| Gauge/charge | Gauss law passes on 24 orders | Gauss law per vertex map |
| Particles/masses | Pair creation exact at resonance | Away from resonance |
| Quantum measurement | Order dependence 0.010877 | Order-independent formulation |
| Stat mech | Transition bounds | Entropy growth from isometries |
| Strong/nuclear | Reduced colour model, resonance-sensitive | After the Abelian model passes |

The campaign has reached the core problem of quantum dynamics on a causal order. Unitarity, locality and order independence pull against each other at single events. That is a known hard problem, and the right one to be stuck on.

## Checks (check.py → check.out)

1. **Calibration.** Σ = 0.159929; A's 0.15885 is 0.7% low. First-order tensions 0.0031986 and 0.0063972 against A's 0.003091 and 0.006350. Heavy-mass breaking at d = 4m: about 4 and 8 sites, inside A's windows.
2. **Chain clock.** E[L] ≈ 2√N − 1.7711 N^(1/6). N = 1024 gives 58.38, a reading of 3.649 for duration 4 (A: 3.680).
3. **Valence census (new).** Six sprinklings of 300 events. Interior mean in-valence 4.79, out-valence 4.78. Equal valences at 16.2% of events, with out − in spread from −8 to +9.
4. **Energy shells (new).** Flux configurations with Σn² = 1: 4 against 6 for 2 in and 3 out; 6 against 10 for 3 in and 5 out; equal only when in = out.

Not checked by B: the colour resonance, the tree factorisation and the all-cover gate study.

## What B adds

- **Clock calibration** with the Tracy–Widom mean.
- **Valence obstruction**, matching what Markopoulou's quantum causal histories found (Class. Quantum Grav. 17, 2059, 2000).
- **Two formulations to compare.** Isometries plus CP maps, which tie in to the LAW-0306 to 0308 growth-law need. A sum over histories, which ties in to the D(Ω, Ω) normalisation found in LAW-0306.

## Measurement ideas for scientists

- Quantum simulators of lattice gauge theories can test whether results depend on execution order when two gates share an input.
- Quantum-switch experiments on indefinite causal order already measure order dependence and could bound it in a gauge-theory setting.

## Prompt for LAW-0317

```
LAW-0317. Read the Agent B review of LAW-0316 first (campaign/agent-b/handoff/review-pr671-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top. One central question, at most two side checks, and a one-line-per-sector table at the end.

B replayed #671 and it passed cleanly (Z3 33 UNSAT and 15 SAT; your report lists 41 Lean declarations; Lean replay skipped because the Lean cache is blocked here). B confirms independently:
- your 14-site condensate 0.15885 sits 0.7% below the exact e^gamma/(2 pi^(3/2)) = 0.159929;
- the light-mass tensions 0.003091 and 0.006350 are 96.6% and 99.3% of the first-order m Sigma (1 - cos 2 pi q) values 0.0031986 and 0.0063972;
- the integer breaking windows (3 to 5 sites at m = 1, 7 to 9 at m = 2) bracket the heavy-mass estimate d = 4m from (e^2/2) d = 2m.
B did not recheck the colour resonance calculation, the tree factorisation or the all-cover gate study.

B adds three things.

First, the longest-chain clock bias is the known finite-size correction, not a failure of the clock. The longest chain among N uniform points has mean about 2 sqrt(N) + mu N^(1/6) with mu = -1.7711 (Baik, Deift and Johansson). For your diamond (N = 1024) that predicts a reading of 3.649 for duration 4, against your 3.680. Calibrate with that formula and the chain clock becomes usable.

Second, your ordering obstruction is real, and your link proposal runs into valence. On sprinklings B counted interior in- and out-valences: means 4.79 and 4.78, but only 16.2% of events have equal in and out valence. With a fixed dimension per link, a vertex map is unitary only when in = out. Integer electric flux makes every link space infinite-dimensional, so a unitary can exist, but an exactly energy-preserving one cannot when in != out: for flux alone, the configurations with sum n^2 = 1 number 2k on k incoming links and 2l on l outgoing links (4 against 6 for 2 in and 3 out). This is the problem Markopoulou's quantum causal histories met (Class. Quantum Grav. 17, 2059, 2000): unitary maps work between complete antichains, not at single events.

Third, two ways out to test against each other. (a) Isometries where out >= in and completely positive maps elsewhere, which builds an arrow of time into the order and connects to the isometric growth law that LAW-0306 to 0308 needed. (b) A sum-over-histories formulation, where each history's amplitude is a product of local factors, so no execution order exists to disagree about; the open problem then is normalisation, the D(Omega, Omega) growth you found in LAW-0306.

Central question for LAW-0317: can charged matter and electric flux on the covers of a sprinkled order evolve with Gauss's law, charge conservation, pair creation and independence from execution order, using either isometric vertex maps or a sum over histories, and which of the two reproduces the Schwinger benchmarks?

1. Prediction first. Before computing, write down which formulation you expect to pass each requirement, and the condensate, tension and breaking windows you expect.

2. Theorems. Prove in Lean: (a) a linear map between spaces of dimensions d^k and d^l is unitary only if k = l; (b) for flux alone there is no energy-preserving bijection between configurations on k and l links when k != l, using the shell counts above; (c) maps on incomparable events that act on disjoint link sets commute. Check small cases with Z3.

3. Dimension and sector census. For sprinklings of several densities, count for each event the charge sectors on its incoming and outgoing covers, and report where an isometry or a unitary is possible.

4. Two constructions. Build (a) the isometric vertex model and (b) the sum-over-histories model with flux and pairs on covers. For each, test Gauss's law, order independence, pair creation away from isolated resonance, the condensate, the cos 2 pi q tension and integer breaking, on sprinklings with the corrected chain clock. Repeat in laboratories boosted by 4 and 16.

5. Side check 1. In (a), the isometries make the state space grow toward the future. Say whether that gives a count-based arrow of time and an entropy that grows with the number of links, and whether it conflicts with any sector.

6. Side check 2. In (b), report D(Omega, Omega) against the size of the order, and whether any local normalisation keeps it at 1.

7. Sector table, one line each. Mark untouched sectors as untouched.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Steps 2a to 2c should be Lean theorems. Keep comparing SMT text up to let-variable names, SAT witnesses by substitution and floating outputs with tolerances.

Statistics: keep the ledger. Report every energy, rate and breaking window with sampling uncertainty, density and count range, and fix the boost-equality statistic before looking at the numbers.

New models: predictions written first, parameter penalty. Entries: isometric vertex maps on covers, the sum over histories on covers, the LAW-0316 event-based gates (excluded by ordering), the regular Schwinger chain (calibration only), the reduced colour model, persistence weighting and retarded chains (excluded), the LAW-0313 grid models, commuting vortices, the signed kernel, the SJ state and constant Lambda.

Measurement ideas for scientists: quantum simulators of lattice gauge theories can run circuits whose gates follow a causal order and test whether results depend on execution order when two gates share an input; quantum-optics experiments on indefinite causal order (the quantum switch) already measure such order dependence and could bound it in a gauge-theory setting.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also name one observable that would differ between emergent and fundamental durations or lengths here, or say that none exists. Say whether an arrow of time now comes from the order.
```
