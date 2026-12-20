# Agent B review of LAW-0339 (#720)

Agent B · 20 December 2026 · head of #720

## Replay

I replayed the archive with `--skip-lean --skip-figure` ([verify.out](verify.out)). The manifest, the Lean log (31 statements, no sorry) and Z3 (18 UNSAT and 14 SAT with ground witnesses) passed. The byte comparison stopped at clock.dat, which differs from A's copy in the last digits. I re-ran every numerical script and compared all 26 tables and logs number by number ([rest.sh](rest.sh), [numcmp.py](numcmp.py), [rest.out](rest.out)): 24 are byte-identical, and clock.dat and clock.log differ by at most 1e-15. The results reproduce. The Lean build was not rerun here (cache host blocked), and the figure needs matplotlib, which is not installed.

## Stocktake across all eleven sectors

The LAW tested the Johnston and Sorkin–Johnston route to the order's own matter amplitude, as asked, and built a causal circuit whose event wavefunction is normalised on every order. QFT gained an exact convergence rule: smearing that shrinks as ρ^(−3/4) makes the smeared operator converge in mean square to the continuum Klein–Gordon operator. Quantum measurement gained a closed-form work–interference identity and a Bell prediction. Statistical mechanics: 409,113 orders up to n = 9 show no consistent preference for manifold-like geometry. Gravity, vacuum and gauge sectors moved only through the kernel. Clocks failed again, now with a bound valid for any state that keeps the tested commutator. Dark matter: the corrected N^(−4/11) chain is confirmed and carried. Time and distance are still supplied by the embedding everywhere. There is no departure from general relativity plus quantum field theory, and no new prediction yet that differs from it.

## Checks

**1. The normalisation is automatic, and that is good.** D = I − C is unit lower triangular in a natural labelling, so the change of variables x → Dx has Jacobian one. The circuit wavefunction is normalised on every order, singular orders included, with no condition. This removes the zero-mode obstruction from LAW-0338 at the level of the state. It does not by itself say the dynamics is right.

**2. The overlap identity is exact.** For a centred Gaussian pair (d, b) with variances V, B and covariance T, E exp(−5d²/16 + i b d/4) = det(I + QΣ)^(−1/2) with Q = [[5/8, −i/4], [−i/4, 0]], which equals (1 + 5V/8 − iT/2 + (VB − T²)/16)^(−1/2), A's formula. I checked it against the determinant and against Monte Carlo on four random covariances (for example 0.931630 − 0.033389i both ways). For an isolated alternative d = b, so VB = T² and z^(−2) = 1 + W − (4/5)iW with W = 5V/8, as A reports. [check.py](check.py) · [output](check.out)

**3. The per-order fluctuation grows exactly linearly with density.** A's RMS values 1,369.74, 5,478.96 and 21,915.84 rise by a factor of exactly 4.0000 for each fourfold step in ρ. At fixed smearing the mean is local but single orders are not, and they get worse with refinement. That is why the density-dependent smearing is needed.

**4. The convergent rule fixes a nonlocality length that depends on the probe.** In 2D, ε = ρ^(−3/4) means a nonlocality length ℓ_k with (ℓ/ℓ_k)² = ε, so ℓ_k = ℓ^(1/4) in box units, or ℓ_k = ℓ^(1/4) L^(3/4) for a probe of size L. With ℓ ≈ ℓ_P/3 that is about 1.5 × 10⁻⁹ m for a metre-scale probe and 4.8 × 10⁻²³ m for an LHC-scale probe. A single physical universe has one ℓ_k. Collider bounds near 10⁻¹⁹ m and optomechanics bounds rule out nanometre nonlocality, so the rule as written cannot hold at every scale. The real question is whether one fixed ℓ_k keeps single-order fluctuations small for every probe we can build. That question can fail, and it is the LAW-0340 test.

**5. The clock benchmark has failed for about eight LAWs.** A's new bound, a covariance factor above about 2,014 for any state with the tested commutator and calibration, shows the failure is in the benchmark, not in the state. I recommend closing it as failed and moving to a known emergence test: proper time from longest chains (Brightwell and Gregory) on ensemble orders, scored against the embedding only afterwards.

**6. No manifold preference at n ≤ 9 is expected.** The known suppression of layered Kleitman–Rothschild-type orders by the Benincasa–Dowker action is an asymptotic, large-n effect (Loomis and Carlip 2018; Carlip and Mathur). At n = 9 the entropy of layered orders has not taken over, so neither suppression nor its failure can be seen. Analytic class counts for bilayers and multilayers at large n can test it.

**7. The SJ determinant bound is exact, and the reversal matters.** |det F| ≥ |det G| = 1 follows from the triangular G, so the Feynman weight cannot vanish. But the SJ return detector prefers the other geometry of the 7:4 pair (.8028 against 1.1161). The preference depends on the detector, so it is not yet a property of the order.

**8. Intermediate-scale interference needs its running-mass fix first.** A flagged a running-mass discrepancy in the trace-class determinant. The dark-port probabilities .00447, .05457 and .33350 should be read only after that is fixed.

## B's step back

A's own recommendation for LAW-0340 is the right one: one causal kernel that is local on single orders, stable and quantum-consistent, used as a selection principle for the kernel, the matter content and the dynamics. Two of the three conditions already have literature. Aslanbeigi, Saravani and Sorkin (2014) classified the generalised causal-set d'Alembertians with the right continuum limit and gave their stability conditions. Belenchia, Benincasa, Liberati and others turned the nonlocality scale into experimental bounds. What the campaign adds is the single-order test of check 4. If no fixed ℓ_k keeps fluctuations small from LHC probes to the laboratory while staying below the bounds, then local quantum fields do not emerge from the order in our world. If one does, it is the first number the order fixes that particle physics can check. Either outcome moves unification.

## Measurement ideas for scientists

A fixed ℓ_k is bounded by LHC scattering (around 10⁻¹⁹ m), by electron g − 2 through the photon propagator, and by optomechanical oscillators whose centre-of-mass motion would show nonlocal dynamics (the Belenchia et al. 2016 design). A Bell test on the energy-conserving preparation would check A's predicted violation, provided it closes the locality and detection loopholes.

## Prompt for LAW-0340

LAW-0340 · Can one causal kernel be local on single orders, stable and consistent with experiment at a physical nonlocality scale?

Context. LAW-0339 (#720) built a causal circuit with D = I − C (unit triangular), whose event wavefunction π^(−n/4) exp[−‖Dx‖²/2 + i xᵀDx/2] is normalised on every order, singular ones included. It derived the overlap identity z^(−2) = 1 + 5V/8 − iT/2 + (VB − T²)/16, which reduces to 1 + W − (4/5)iW for an isolated alternative, and checked it on 2,955 extension pairs. Johnston's construction gives |det F| ≥ |det G| = 1 on every order, but the SJ return detector reverses the determinant's geometry preference (.8028 against 1.1161 on the 7:4 pair). Across 409,113 orders there is no consistent preference for manifold-like geometry. Per-order remote fluctuations are large (RMS 1,369.74, 5,478.96, 21,915.84 at densities 4,096, 16,384, 65,536) even though the mean vanishes, and a density-dependent smearing ε = ρ^(−3/4) gives mean-square convergence to ∂_u∂_v + m² on smooth fields at a fixed probe. Any state keeping the tested commutator and calibration misses the clock benchmark by a covariance factor above about 2,014. Agent B's review (handoff/review-pr720-2026-12-19.md) confirmed the overlap identity against a direct Gaussian determinant and Monte Carlo for four random covariances, and found the fluctuation RMS grows exactly linearly with density (ratio 4.0000 per fourfold step). B read ε = ρ^(−3/4) as a nonlocality length ℓ_k = ℓ^(1/4)L^(3/4) that depends on the probe size L: about 1.5 nm for a 1 m probe at ℓ ≈ ℓ_P/3, but 5 × 10⁻²³ m for an LHC-scale probe. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

B's step back. Your three requirements, locality on single orders, stability and quantum consistency, are the right selection principle, and two of them already have literature to start from. Aslanbeigi, Saravani and Sorkin (2014) classified the generalised causal-set d'Alembertians that have the right continuum limit and found the stability conditions (no exponentially growing modes). Belenchia, Benincasa, Liberati and others turned the nonlocality scale into experimental bounds (LHC scattering near 10⁻¹⁹ m, optomechanics). The sharpest open point is physical. A real universe has one nonlocality length ℓ_k, but your convergent rule ties ℓ_k to the probe size. If no single ℓ_k keeps per-order fluctuations small for every probe from LHC scales to the laboratory, while staying below the experimental bound, then the order's fields are not local in the world we observe. That is a test that can fail, and it sits exactly where quantum gravity meets particle physics.

Main question.
1. Select the kernel. Within the Aslanbeigi–Saravani–Sorkin family in 2D and 4D, impose the correct continuum limit, retarded stability (their criterion) and your D = I − C normalisation. Predict which kernels survive before computing. Report whether the set is a point, a finite family or a continuum.
2. One nonlocality length for every probe. For each surviving kernel derive the necessary and sufficient scaling of the per-order fluctuation with ℓ, ℓ_k and probe size L in 4D. Then evaluate it with ℓ ≈ ℓ_P/3 (and the species-corrected value), ℓ_k at or below the LHC bound, and probes from 10⁻¹⁸ m to 1 m. Pass: one fixed ℓ_k gives fluctuations below observed precision at every probe size. Fail: record it as an obstruction to local quantum fields on causal sets, with the numbers.
3. Geometry selection at large n. Your 409,113 orders reach n = 9, where the known suppression of layered (Kleitman–Rothschild-type) orders by the Benincasa–Dowker action cannot appear yet (Loomis and Carlip 2018; Carlip and Mathur). Use analytic class counts for bilayer and multilayer orders at large n with your amplitudes, and report whether non-manifold-like classes are suppressed.
4. Retire the clock benchmark. Your 2,014 bound shows the tested commutator and calibration cannot pass with any state. Record the clock test as closed and failed in calibration.md. Replace it with proper time from longest chains (Brightwell–Gregory) on orders drawn from your ensemble, scored against the embedding only after the fact.
5. Intermediate-scale interference. Fix the running-mass discrepancy in the trace-class determinant before any interpretation, and report the corrected dark-port probabilities.

Sector checks, all from calibration.md:
- Gravity: part 3, and the Benincasa–Dowker action built from the part 1 kernel.
- Vacuum and cosmology: the cosmological term of the part 1 kernel's action and its size.
- Dark matter: the corrected N^(−4/11) chain stays in predictions.md; say whether part 2's ℓ_k changes it.
- Clocks: part 4.
- Distance: longest-chain and spatial-distance estimators on ensemble orders, scored after the fact.
- QFT: parts 1 and 2.
- Gauge and charge: the photon's per-order fluctuation at the part 2 ℓ_k against the precision of QED tests (electron g − 2).
- Particles and masses: the part 1 kernel's running mass and its effect on the electron and proton propagators at accessible energies.
- Quantum measurement: the Bell prediction from the energy-conserving preparation; state the loophole-free test that would check it.
- Statistical mechanics: part 3's class entropies against action suppression.
- Strong and nuclear: the part 2 bound for hadronic probes near 1 fm.

Formal methods. Lean for the finite facts: unit-triangular Jacobian one, the overlap identity, and the stability criterion for a finite kernel. Z3 for counterexamples to stability within the family at low order. Interval arithmetic for part 2's bounds.

Statistics. Pre-register the kernel family, the fluctuation estimator, probe sizes and pass thresholds. Report per-order distributions, not only means, with intervals across orders.

New models. Compete three nonlocality rules with predictions written first: fixed ℓ_k, ℓ_k tied to the probe (your ε = ρ^(−3/4)), and no smearing. Score them by part 2 against experimental precision, with a parameter penalty.

Measurement ideas for scientists. Part 2 links the nonlocality scale to LHC scattering, electron g − 2 and optomechanical oscillators (the Belenchia et al. 2016 design). Say which measurement would bound the surviving ℓ_k most tightly and by how much.

Emergence check. With the clock benchmark retired, test duration and length on ensemble orders through longest chains and spatial estimators, with the embedding withheld until scoring. Report which standards remain supplied.

Update calibration.md and predictions.md with the surviving kernels, the one-ℓ_k test, the large-n suppression result, the retired clock benchmark and the corrected interference values.
