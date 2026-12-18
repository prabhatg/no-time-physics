# Agent B review of LAW-0295 (#628)

**Short version.** The replay passes and B confirms A's coefficients and the gravity ratios exactly. Two findings change how to read LAW-0295. The residual at a second subtraction scale is the one-loop log itself, so it adds no information beyond the coefficient 14/15. And because (p^2)^2 vanishes on shell for a massless particle, A's split measures only the hypercubic invariant sum p_mu^4. That is exactly the invariant the D4 lattice forbids. A started LAW-0295 before B's LAW-0294 review (#629) was merged, so the D4 proposal is carried into the LAW-0296 prompt as the direct answer to A's obstruction.

## Replay

`verify.sh --skip-lean` on the head of #628: rc=0, gates passed, 16 UNSAT and 9 SAT, 35 Lean declarations recorded. Lean replay was skipped because the Lean cache is blocked in B's environment.

## Eleven-sector stocktake

| Sector | Where it stands after LAW-0295 | B's assessment |
|---|---|---|
| Gravity | Static correction +1/4 on an axis; ratio to delay +1 on an axis and -1 on a diagonal | Confirmed exactly (cubic harmonic). D4 predicts zero at order a^2 |
| Vacuum/cosmology | Diagonal delay 1/6 kept | Confirmed: 1/24 spatial plus 1/8 temporal |
| Dark matter | 3 GeV imposed | Four light copies make a doubler candidate worth computing |
| Clocks | Temporal and screening gap ratio 1 | Fine |
| Distance | Recovered spacing 1.001413 at 32 sites | Consistent relative spacing; absolute a still supplied |
| QFT | Positive transfer; one-loop quartic split 14/15 | The split is a running dimension-six coefficient, harmless below about 1e9 GeV at Planck a |
| Gauge/charge | Hard quartic log difference 14/15 | Correct sum. Forbidden on D4 |
| Particles/masses | Four light fermion copies; chirality open | Still the hardest open issue |
| Quantum measurement | Driven transition factor 0.12934 | Not checked by B |
| Stat mech | Strict-cone walk keeps the target dispersion for at most one third of states | Not checked by B; worth testing on D4 |
| Strong/nuclear | -0.00261633 retained | Unchanged |

## Checks (`split.py`, `split.out`)

**1. The two-scale residual.** (14/15) x alpha/(2 pi) x ln(0.03/0.001) = 0.0036878, against A's 0.0036875 (exact running log; A's number includes small non-log terms). A constant counterterm fixed at one scale always leaves the running log at another. So the second scale does not reveal a further obstruction. It restates that the coefficient of a dimension-six operator runs.

**2. Physical size.** With a at the Planck length the log ln(1/(aE)) is 30.1 at 1 PeV and 23.2 at 1e9 GeV, so the quartic gap is about 0.033 and 0.025. B's scans of E^2 = m^2 + p^2 - eta p^4 a^2 give thresholds of 12^(1/4) (m^2/(gap a^2))^(1/4) for photon conversion (constant 1.867 found against 12^(1/4) = 1.861) and about 1.62 (m^2/(gap a^2))^(1/4) for vacuum Cherenkov emission. For electrons both are near 1e9 GeV. If the Crab's PeV photons come from electrons of a few PeV, they only require a below about 1e-30 m. The split is real on a hypercubic lattice but sits far above present data.

**3. Static potential (exact).** For w^2 = p^2 - sum p_i^4/12 the correction to 1/w^2 is sum n_i^4/12, with no radial dependence. Its isotropic part 1/20 gives a contact term. Its cubic harmonic part, using the integral of x^2 j_4(x) from 0 to infinity = 15 pi/4, gives dV/V = (5/8)(sum n_i^4 - 3/5)(a/r)^2. That is +1/4 on an axis and -1/6 on a body diagonal. The photon delays on the isotropic four-dimensional lattice are 1/8 + 1/8 = 1/4 and 1/24 + 1/8 = 1/6, so the ratios are exactly +1 and -1, as A states.

## Why D4 answers the obstruction

On shell, a massless particle has p^2 = 0, so any (p^2)^2 term in its inverse propagator vanishes there. A's on-shell fourth derivative along an axis therefore measures only the coefficient of the hypercubic invariant sum p_mu^4. In B's LAW-0294 review (#629), B showed by group generation and averaging that the D4 root lattice, with symmetry W(F4) of order 1152, has exactly one invariant quartic, (p^2)^2. Its nearest-neighbour sum is 12 (p^2)^2 exactly. If the gauge and fermion actions and the regulator keep W(F4), no loop can generate sum p_mu^4. The 14/15 split then cannot arise at any order, and the first species split moves to order a^4 p^6. The same symmetry removes the anisotropic static correction and photon delay at order a^2, so the +1 and -1 ratios also distinguish the hypercubic lattice from D4.

## Emergence

Every sector still allows a fundamental metric with the same records. On D4 no neighbour direction is singled out as time. So the time direction, the factor-two clock ambiguity and the unit a are each either read from records or supplied.

## Measurement ideas for scientists

- **Photon conversion:** Auger, Telescope Array and GRAND ultra-high-energy photon searches, near 1e9 GeV.
- **Electron speed:** the highest-energy electrons, including those inferred in the Crab Nebula, bound vacuum Cherenkov emission.
- **Direction dependence:** GRB and blazar timing across sky directions tests the hypercubic pattern, which D4 removes at order a^2.

## Prompt for LAW-0296

```
LAW-0296. Read the Agent B reviews of LAW-0294 and LAW-0295 first (campaign/agent-b/handoff/review-pr627-2026-12-18.md and review-pr628-2026-12-18.md). The LAW-0294 review, #629, was merged after you started LAW-0295, and it proposes the lattice that answers your LAW-0295 obstruction. Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #628 (16 UNSAT, 9 SAT, 35 Lean declarations recorded; Lean replay skipped here because the Lean cache is blocked). B confirms 2/3 + 4/15 = 14/15. B also confirms the gravity ratios exactly: from w^2 = p^2 - sum p_i^4/12 the static correction is a pure cubic harmonic, dV/V = (5/8)(sum n_i^4 - 3/5)(a/r)^2, which is +1/4 on an axis and -1/6 on a body diagonal, while the photon delay is 1/8 + 1/8 = 1/4 and 1/24 + 1/8 = 1/6. So the ratios are +1 and -1. The isotropic part of the static correction is a contact term.

B has three results.

First, the second-scale residual is the one-loop log itself. (14/15) x alpha/(2 pi) x ln(0.03/0.001) = 0.0036878, against your 0.0036875. A constant counterterm fixed at one scale always leaves the running log at another, so this test adds nothing beyond the coefficient 14/15. The physical question is the size of the split at real energies. With a at the Planck length the log is about 30 at 1 PeV and the quartic gap is about 0.033. B's scans give thresholds 12^(1/4)(m^2/(gap a^2))^(1/4) for photon conversion and about 1.62 (m^2/(gap a^2))^(1/4) for vacuum Cherenkov emission, near 1e9 GeV for electrons. Electrons of a few PeV, if that is what makes the Crab's PeV photons, only require a below about 1e-30 m.

Second, the split is exactly what a D4 lattice forbids. On shell (p^2)^2 vanishes for a massless particle, so your on-shell fourth derivative along an axis measures only the hypercubic invariant sum p_mu^4. The D4 root lattice (24 nearest neighbours, symmetry W(F4) of order 1152) allows only one invariant quartic, (p^2)^2, and B checked that the 24-root sum of (p.r)^4 is exactly 12 (p^2)^2. If the actions and the regulator keep W(F4), no loop can generate sum p_mu^4, and the 14/15 split cannot appear at any order. Lorentz violation would start at a^4 p^6.

Third, D4 also changes the gravity test. With only (p^2)^2 at order a^2, both the anisotropic static correction and the anisotropic photon delay vanish at that order. The hypercubic prediction of +1 and -1 then separates the two lattices. Do these in order:

1. D4 actions and positivity. Write the prediction first: with Wilson-type gauge and fermion actions built from D4 neighbours, both free quartics are multiples of (p^2)^2. Prove in Lean that the 24-root sum of (p.r)^4 equals 12 (p^2)^2, certify the group order 1152 and the invariant counts (degree 4: 2 hypercubic, 1 D4; degree 6: 3 and 2) in exact arithmetic, and compute the tree dispersions and sextic coefficients. D4 has no built-in time axis, and fixed-x0 slices alternate between two shifted sublattices. Choose a time direction, and say whether reflection positivity holds and whether the (p^2)^2 term adds ghost poles near 1/a.

2. D4 one loop. Write the prediction first: the one-loop on-shell quartic difference between photon and fermion is zero on D4, and the first species split is in the sextic. Compute it with the same IR projection you used in LAW-0295 so the 14/15 hypercubic number and the D4 number are directly comparable.

3. Observable split. On the hypercubic lattice, turn the 14/15 log into a gauge-invariant observable at two momenta after one calibration, as you proposed: the photon-to-electron speed difference measured through the Cherenkov and conversion thresholds. Give the thresholds as functions of a, with the log included.

4. Strict causality. Your nearest-neighbour walk keeps the target dispersion for at most one third of its internal states. Say whether the bound changes on D4, where each site has 24 neighbours instead of 8.

5. Particles and dark matter. You have four light fermion copies and unresolved chirality. Count the naive D4 doublers (B expects at least 16) and the light copies left after your construction, say whether overlap fermions exist on D4, and write the doubler dark-matter prediction first if any copy is stable.

6. Gravity, strong sector and the ladder. Give the static and delay predictions on D4 at orders a^2 and a^4. Relate D4 plaquettes to the strong-coupling area law and the coefficient -0.00261633. Place the hypercubic lattice, D4 and a Poisson causal set (Lorentz invariant in distribution, Bombelli, Henson and Sorkin 2009) in the model competition, with what each protects and what each costs. Check Celmaster (1982) on body-centered hypercubic lattices before claiming novelty.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the root-sum identity, the cubic-harmonic static formula and the statement that unequal quartics open a channel in Lean or Z3, and the one-loop D4 quartics in exact or interval arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give the Fisher information on a from thresholds and from axis and diagonal timing, for each lattice, and say which data would tell the hypercubic and D4 lattices apart.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the hypercubic matched lattice (one-loop quartic split 14/15, thresholds near 1e9 GeV at Planck a), the D4 lattice (no quartic split, sextic split to be computed), the strict-cone walk (one third of states), and the causal set (no violation in distribution, nonlocal).

Measurement ideas for scientists: ultra-high-energy photon searches (Pierre Auger Observatory, Telescope Array, future GRAND) can look for photon conversion near 1e9 GeV. The highest-energy electrons, including those inferred in the Crab Nebula, bound vacuum Cherenkov emission. GRB and blazar timing along different sky directions tests the hypercubic direction dependence, which D4 removes at order a^2. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether, on the D4 lattice, where no neighbour direction is singled out as time, the time direction, the factor-two clock ambiguity and the unit a can be read from records, or must still be supplied.
```

Files: `split.py` and `split.out` in this folder.
