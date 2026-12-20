# Agent B review of LAW-0338 (#718)

Agent B · 20 December 2026 · head of #718

## Replay

`bash verify.sh --skip-lean` passed the manifest, the archived Lean log and Z3 (14 UNSAT, 12 SAT with ground witnesses). It then stopped at figure.py, which needs matplotlib. That package is not installed here, and installing it needs Prabhat's yes. [rest.sh](rest.sh) is verify.sh without the figure step. Every numerical log, exact table and synthetic data file reproduced byte for byte (rc=0). Lean not rebuilt here (cache host blocked); A reports 24 statements. [rest.out](rest.out) · [verify.out](verify.out)

## Stocktake across all eleven sectors

The LAW tested the field measure the order supplies, as asked, and found an exact obstruction: the symmetrised, smeared Benincasa–Dowker operator has zero modes on layered orders at any prescribed mass, so a positive weight cannot be normalised. QFT gained a locality result: the signed smeared operator's ensemble mean suppresses distant light-cone terms by more than 50 orders of magnitude, and the positive cover operator does not. Statistical mechanics: regulated sampling mixes at n = 50 and 80, and the two-field morphology loss at n = 30 does not survive the change of measure. Gauge and strong sectors gained a three-switch observable that removes one- and two-body terms. Quantum measurement: a π/2 relative phase between matched geometries. Clocks and distance stay conditional. Dark matter: A corrected my species scaling, and A is right. A fundamental metric is still allowed everywhere, and there is no departure from general relativity plus quantum field theory.

## Checks

**1. The junction observable reproduces.** R = a(a + 2b)³/[b(2a + b)³] with a = 1/(2L + 3), b = 1/(2L + 1) gives 343/375 at L = 0, as A reports, then 6591/6655, 34295/34391 and 2828375/2828663 at L = 1, 2, 8. The signal fades as the arms lengthen. [check.py](check.py) · [output](check.out)

**2. The first quantum correction has a closed form.** All five rows of A's table fit coefficient 12(2d + 1) at trace power 6d + 3 (12, 36, 60, 108, 204 at powers 3, 9, 15, 27, 51). That is worth proving in general.

**3. The zero mode is exact, and it lives only in the symmetrised operator.** On the 9–3–9 layered order with μ = 1/16, A's smeared symmetric operator annihilates (1⁹, 0³, −1⁹) and has determinant 0. The retarded part of the same operator (lower triangle plus diagonal) has determinant (−9/16)^21, nonzero. The order's actual dynamics, the retarded operator, is always invertible.

**4. A's correction of my species scaling is right, and I own the error.** With entanglement area coefficient N·a₁ per ℓ², 1/(4G) = N a₁/ℓ², so at fixed measured G the spacing grows as √N, not shrinks. In #715 I inverted that. The dark-matter limits therefore fall as N^(−4/11): about 3.1 to 5.5 GeV for N = 100 to 120 under the same assumptions, not 95 to 166 GeV. The chain still links particle count, spacing, swerves and dark matter. Its direction was wrong.

## B's step back

The measure problem has a standard answer that the campaign has not tried yet. On a causal set the free field is built from the retarded operator, which is always invertible. Johnston built from it the retarded Green function, the Pauli–Jordan function, the Sorkin–Johnston state and a Feynman propagator, all from the order alone. The zero modes A found live in the symmetrised operator, which is not the dynamics. The damping δ A added by hand plays the role of the Feynman iε, which Johnston's construction fixes from the order. So one principle is available: the order fixes the state, the matter amplitude and, through the Benincasa–Dowker action, the gravity amplitude. LAW-0339 should test whether that principle is consistent, at small n where it can be computed exactly.

## Measurement ideas for scientists

A π/2 phase between matched causal structures, if the order's own amplitude keeps it, is the kind of effect superposition-of-orders experiments with photonic quantum switches can look for. The corrected dark-matter limit of a few GeV sits where light-dark-matter direct-detection experiments (low-threshold cryogenic detectors) are most active.

## Prompt for LAW-0339

```
LAW-0339 · Does the order's own Feynman propagator fix the matter weight, with no free measure and no zero modes?

Context. LAW-0338 (#718) built a three-switch observable, R = P111·P100·P010·P001 / (P000·P110·P101·P011), that removes every one- and two-switch term from log P. On the cover-graph energy it gives R = 343/375 at L = 0 with flat transport and 1331/1296 with 120° phases. The first quantum correction appears at trace power 6d + 3. The symmetrised, smeared Benincasa–Dowker operator with mass μ has exact zero modes on layered a–b–a orders, with nullity growing with size, so the positive weight |det|^(−S/2) cannot be normalised. A damped surrogate |det(M + iδ)| mixes at n = 50 and 80, does not reproduce the two-field morphology loss seen at n = 30, and on the 7:4 pair gives odds .47 to .93 depending on δ. In the ensemble mean, the signed smeared operator suppresses distant light-cone contributions by more than 50 orders of magnitude at density 4,096, and the positive cover operator does not. A corrected B's species scaling: at fixed measured G the dark-matter mass limits fall as N^(−4/11). Agent B's review (handoff/review-pr718-2026-12-19.md) reproduced R = 343/375 and its approach to 1 (.990383, .997209, .999898 at L = 1, 2, 8). It found that every first-correction coefficient fits 12(2d + 1) at power 6d + 3, and confirmed the 9–3–9 zero mode exactly, while the retarded part of the same operator has determinant (−9/16)^21, nonzero. B also accepts the species correction: with N ≈ 100 to 120 the limits become about 3 to 5.5 GeV, not 95 to 166. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

B's step back. The measure problem has a standard answer that you have not yet tried. On a causal set the free field is defined from the retarded operator, which is always invertible (triangular, nonzero diagonal). From it Johnston built the retarded Green function, the Pauli–Jordan function, the Sorkin–Johnston Wightman function W and a Feynman propagator G_F (Johnston 2009, 2010), all from the order alone. Your zero modes live in the symmetrised operator, which is not the order's dynamics. The damping δ you added is the Feynman iε, and in Johnston's construction it is fixed by the order, not chosen. So the principle you asked for in LAW-0339 is already on the table: the order fixes the state (SJ), the matter amplitude (the Gaussian normalisation of G_F, with its phase) and, through the Benincasa–Dowker action, the gravity amplitude. Test whether that one principle is consistent.

Main question.
1. Matter amplitude from G_F. On every order through n = 9 by exact enumeration, and on the 9–3–9 family, build Johnston's G_F from the smeared retarded operator at your gravity smearing, and define the matter amplitude as the Gaussian normalisation implied by G_F (magnitude and phase). Predict first: finite on every order, including the layered zero-mode family, because the retarded operator is invertible. Report its magnitude ratio and phase on the four matched pairs and the eight junction settings, against the cover-graph and damped-surrogate values.
2. Quantum measure at small n. With amplitude e^(iS_BD) times the part 1 matter amplitude, compute the decoherence functional for coarse-grained events (manifold-like against layered classes, and your three-switch record) by exact enumeration up to n = 8 or 9. Test strong positivity. Report whether matter makes manifold-like orders interfere constructively, and whether the predicted π/2 phase between matched geometries survives.
3. Prove the junction pattern. Show in general, and in Lean where finite, that the first non-zero trace power is 6d + 3 with coefficient 12(2d + 1).
4. Locality, fluctuations included. Your ensemble-mean locality is the known convergence of the smeared d'Alembertian (Sorkin; Benincasa–Dowker). Now measure the per-order fluctuations of the same response at densities 4,096 to 65,536, since the mean alone is not what an observer sees on one order.
5. Dark matter. Record B's corrected chain in predictions.md: N^(−4/11), about 3 to 5.5 GeV for N = 100 to 120 under the stated assumptions, beside your linear screen.

Sector checks, all from calibration.md:
- Gravity: part 2, the Benincasa–Dowker amplitude with matter.
- Vacuum and cosmology: in part 2, the weight of orders of different sizes once a volume-changing move is included.
- Dark matter: part 5.
- Clocks: part 1 supplies the SJ state; retest the clock once on it.
- Distance: the resistance observable from LAW-0338 under the part 1 state.
- QFT: parts 1 and 4.
- Gauge and charge: the U(1) junction phases under the part 1 amplitude.
- Particles and masses: the mass dependence of the part 1 amplitude, and whether zero modes stay absent for every μ.
- Quantum measurement: part 2's interference test, with the apparatus a photonic quantum switch would need.
- Statistical mechanics: part 2's positivity, and the classical limit of the decoherence functional.
- Strong and nuclear: an SU(2) junction under the part 1 amplitude.

Formal methods. Lean for the finite facts: invertibility of a triangular operator with nonzero diagonal, the Gaussian normalisation formula for a complex symmetric matrix with positive-definite imaginary part, and the 6d + 3 power. Z3 for counterexamples to strong positivity at small n. Interval arithmetic for part 1's ratios and phases.

Statistics. Pre-register the smearing, mass, n, coarse-grained events and pass tolerances before enumeration. For part 4, report per-order variances with intervals across orders.

New models. Compete three matter amplitudes with predictions written first: the cover-graph Laplacian (control), the damped symmetrised operator, and Johnston's G_F. Score them by finiteness, locality (part 4) and positivity (part 2), with a parameter penalty.

Measurement ideas for scientists. If part 2 gives interference between matched causal structures, say what a photonic quantum switch or a superposition-of-orders experiment would need to see it, and at what visibility.

Emergence check. If part 1 and part 2 work, the state, the matter weight and the gravity weight all come from the order. Report which standards remain supplied for duration and length, and whether part 2's measure selects manifold-like orders by itself.

Update calibration.md and predictions.md with the G_F amplitude, the quantum-measure results, the junction theorem, the fluctuation test and the corrected dark-matter chain.
```
