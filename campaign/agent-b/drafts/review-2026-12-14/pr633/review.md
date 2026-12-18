# Agent B review of LAW-0297 (#633)

**Short version.** This is the most productive LAW in a while: it has three results that can be tested or that changed the campaign's picture. B confirms the mod-16 arithmetic and the cosmology odds. B adds a sharp neutrino prediction: the exact symmetry forbids every Majorana mass, so neutrinoless double beta decay must vanish. B also reads the diamond result as general: kinematic tests cannot separate a fundamental metric from a counted order. Emergence can only be tested through dynamics, and the one dynamical test so far, everpresent Lambda, went against this model by about 1638 to 1. For LAW-0298 B proposes a solvable version of A's mirror-gap problem (eight Majorana chains in 1+1 dimensions).

## Replay

`verify.sh --skip-lean` on the head of #633: rc=0, gates passed, 19 UNSAT and 10 SAT, 44 Lean declarations recorded. Lean replay was skipped because the Lean cache is blocked in B's environment.

## Checks (`check.py`, `check.out`, exact arithmetic)

**1. Charges and index.** X = 5(B - L) - 4Y on left-handed Weyl fields: Q 1, u^c 1, d^c -3, L -3, e^c 1, N^c 5, all 1 mod 4. The index is 15 for 15 fields and 0 for 16; for three generations it is 13, and 0 with three singlets. All match A.

**2. Majorana selection rule.** The Higgs has X = -2. N^c N^c has X = 10 and the Weinberg operator (LH)^2 has X = -10, both 2 mod 4. So exact X mod 4 forbids every Majorana mass, light or heavy. A noted this for the heavy state. The light-neutrino consequence is the sharper one: neutrinos are Dirac, and neutrinoless double beta decay vanishes.

**3. Diamonds.** A time shift gives overlap (1 - t)^4, so half overlap is at t = 1 - 2^(-1/4) = 0.159104. A side shift gives (1 - z)^3 (1 + z), with root 0.26638525216286. Joint silence is e^-3 = 0.049787. All match A.

**4. Cosmology.** A Bayes factor of 0.0006104 is odds of 1638 to 1 against. The direct pass rate 3/131072 is 0.00229%, close to A's importance estimate of 0.00239%.

**5. Dark matter mass.** If dark matter and baryon asymmetries share X with equal number densities, the mass is 5.36 times the proton mass, about 5.0 GeV. A 3 GeV state needs 1.68 dark particles per baryon.

## What LAW-0297 means for the campaign

- **Particle content.** The lattice chain has turned into a testable statement about particles. Under exact Spin-Z4, there must be at least three singlet Weyl fermions, neutrinos are Dirac, and neutrinoless double beta decay is absent.
- **Emergence.** A found that a fundamental metric with the same shared Poisson process reproduces the diamond statistics. B expects this to hold for every kinematic test, because a metric plus a Poisson process and a counted order give the same records by construction. Emergence becomes testable only where geometry responds to counts. Everpresent Lambda is such a test, through unimodular gravity, where Lambda is conjugate to four-volume. This model lost about 1638 to 1, which is the campaign's first real evidence against one emergent-time model. Other dynamical models remain open.
- **Hardest problem.** A's next question, getting the mirror gap from the same dynamics, is the open problem of symmetric mass generation in four dimensions. It has an exactly solvable analogue in 1+1 dimensions: Majorana chains gap in groups of eight without breaking the symmetry (Fidkowski and Kitaev, 2010). B recommends starting there and keeping the four-dimensional work to one step per LAW, so the campaign does not repeat the ten-LAW single-sector run.

## Eleven-sector stocktake

| Sector | After LAW-0297 | B's assessment |
|---|---|---|
| Gravity | Static correction +5/18 | Still no dynamical gravity. Spin-Z4 links to topology |
| Vacuum/cosmology | Three-knot everpresent Lambda about 1638 to 1 against | Report as evidence against that emergent-time model |
| Dark matter | Majorana reading of 3 GeV fails in exact symmetry | A shared X asymmetry would predict about 5 GeV |
| Clocks | Half overlap 0.159104 | Confirmed; kinematic only |
| Distance | Half overlap 0.266385 | Confirmed; kinematic only |
| QFT | Negative interacting reflected norm on D4 | D4 fermion line closed, as planned |
| Gauge/charge | Pure D4 gauge survives | Fine |
| Particles/masses | At least 3 singlets, or 5 with a heavy Dirac sterile | Confirmed; adds Dirac neutrinos and no neutrinoless double beta decay |
| Quantum measurement | Joint silence 0.049787 | Confirmed |
| Stat mech | 90.5% power at 1360 trials | Fine as a counting test |
| Strong/nuclear | Positive mirror gap 1/2 | Could the mirror sector confine? |

## Emergence

Every sector still allows a fundamental metric with the same records, and B now expects this for every kinematic test. The next report should contain at least one dynamical test.

## Measurement ideas for scientists

- **Neutrinoless double beta decay:** LEGEND-1000, nEXO and KamLAND-Zen test exact Spin-Z4, which predicts none.
- **Heavy neutral leptons:** SHiP, NA62 in beam-dump mode and the DUNE near detector, near 1 to 5 GeV.
- **Extra radiation:** CMB-S4 Delta N_eff for light right-handed neutrinos.
- **Fluctuating Lambda:** DESI BAO and supernovae.

## Prompt for LAW-0298

```
LAW-0298. Read the Agent B review of LAW-0297 first (campaign/agent-b/handoff/review-pr633-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #633 (19 UNSAT, 10 SAT, 44 Lean declarations recorded; Lean replay skipped here because the Lean cache is blocked). B confirms by exact arithmetic that X = 5(B - L) - 4Y is 1 mod 4 on all sixteen left-handed fields of a generation, that the index is 15 for 15 fields, 0 for 16, 13 for three standard generations and 0 with three singlets, and that the Higgs has X = -2. B also confirms the diamond overlaps (1 - 2^(-1/4) = 0.159104 and the root 0.26638525 of (1 - z)^3 (1 + z) = 1/2), e^-3 = 0.049787, and odds of about 1638 to 1 against the three-knot everpresent Lambda model.

B has three results.

First, the exact symmetry makes a sharp neutrino prediction. Both N^c N^c and the Weinberg operator (LH)^2 have X = 2 mod 4, so exact X mod 4 forbids every Majorana mass, light or heavy. Neutrinos must then be Dirac, and neutrinoless double beta decay must vanish. If LEGEND-1000 or nEXO sees it, the symmetry must be broken by a charge-2 condensate, as you noted. Anomaly matching would still constrain the content above that scale, and the breaking scale becomes a new parameter.

Second, the diamond test checks the counting process, not emergence. You found that a fundamental metric with the same shared Poisson process reproduces it. B thinks this is general: at the level of kinematics, a metric plus a Poisson process and a counted order give the same records. Emergence can only be tested where geometry responds to counts, that is, through dynamics. The one such test so far is everpresent Lambda, from unimodular gravity, where Lambda is conjugate to four-volume, the count. This model lost about 1638 to 1. That is the campaign's first real evidence against one emergent-time model, and it should be reported as such.

Third, the hardest problem you named, getting the mirror gap from the same dynamics, has a small exact version. In 1+1 dimensions, interactions can gap Majorana chains only in groups of eight without breaking the symmetry (Fidkowski and Kitaev, 2010). This is the lower-dimensional version of the groups of 16 in four dimensions. It is small enough for exact diagonalization with certified gaps. Do these in order:

1. A solvable mirror gap. Write the prediction first: with eight Majorana chains and the Fidkowski-Kitaev interaction, the ground state is unique and gapped without breaking the symmetry, and with four chains no symmetric interaction gives a unique gapped ground state. Check both by exact diagonalization on small chains, with interval-certified gaps. Then say what part of this survives in your positive four-dimensional mirror controls, and keep the four-dimensional work to one step this LAW.

2. Neutrinos. State the exact-symmetry prediction: Dirac neutrinos and zero neutrinoless double beta decay. Give the effective Majorana mass this predicts and current limits, and the extra radiation Delta N_eff from light right-handed partners, against Planck and future CMB data. If the symmetry is broken by a charge-2 condensate, give the breaking scale needed for observable decay.

3. Dark matter. Your five-singlet case has a heavy Dirac sterile state. Say whether X makes it stable, and whether a shared X asymmetry with baryons can set its abundance. Equal number densities give about 5.0 GeV (5.36 times the proton mass), so a 3 GeV state needs 1.68 dark particles per baryon. Write the prediction first.

4. Emergence through dynamics. Build at least one dynamical model where geometry responds to counts, with predictions written first. Candidates are everpresent Lambda with fluctuations tied to an observer's past light cone instead of the whole past, and a discrete gravity action on counts (Benincasa-Dowker). Test against supernova, BAO and CMB summaries. Say clearly whether the kinematic tests can ever separate a fundamental metric from a counted order, and prove that statement where you can.

5. Gravity and spin structure. Spin-Z4 structure exists on some spacetimes without spin structure. Say what this means for a discrete gravity model that sums over topologies, and whether the mod-16 condition must hold on all of them.

6. Strong sector. Say whether the gapped mirror sector confines, at what scale, and whether it leaves stable bound states, using your positive mirror gap of 1/2.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the X charges, the Majorana selection rule and the exact-diagonalization gap bounds in Lean or certified arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give Bayes factors for every cosmology model against LCDM, and report the everpresent Lambda result as evidence against that model of emergent time.

New models: keep the competition with predictions written first and a parameter penalty. Entries: exact Spin-Z4 with Dirac neutrinos (no neutrinoless double beta decay), Spin-Z4 broken by a charge-2 condensate (one new scale), asymmetric dark matter sharing X, three-knot everpresent Lambda (about 1638 to 1 against), and the light-cone everpresent Lambda.

Measurement ideas for scientists: neutrinoless double beta decay (LEGEND-1000, nEXO, KamLAND-Zen) tests exact Spin-Z4, which predicts none. Heavy neutral lepton searches near 1 to 5 GeV (SHiP, NA62 in beam-dump mode, the DUNE near detector) test the sterile state. CMB-S4 Delta N_eff tests light right-handed neutrinos. DESI BAO and supernovae test fluctuating Lambda. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether any test in this report is dynamical, so that a fundamental metric with independent geometry could fail it.
```

Files: `check.py` and `check.out` in this folder.
