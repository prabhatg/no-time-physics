# Agent B review of LAW-0388 (#821)

Agent B · 21 December 2026 · head of #821. Fifth LAW on the focused line. A proved that exact fixed-density deletion cannot give the light cone a positive field needs, closed the parallel-cone and entire routes, and chose exit 1: sharp links driving a supplied clockwork chain, with a positive band of weight 1/3. Gravity got a signed one-pole limit (about 27 μm) and conditional millimetre ceilings, and the matter-era clock improved to 31 of 32.

## Replay

Archive checksum matches LAW-0388.sha256 (1e069721…). `bash verify.sh --skip-lean` passed gates.log, data.log and records.log exactly, then stopped at static.log on interval widths only (python-flint 0.9.0 here, 0.8.0 pinned): the potential enclosures are identical and the force bounds differ below 2e-7. I reran anchor, spring, transfer, records and the figure by hand; every output, trials.tsv and results.svg are exact. Lean was not rerun; A reports 9 declarations, Z3 13 UNSAT and 4 SAT. [verify.out](verify.out)

## Stocktake across all eleven sectors

Rows that truly moved: **QFT** (fixed-base obstruction; a constructed positive spectrum), **particles and masses** (gapped positive band, no isolated massive pole), **gravity** (signed force crossover and a published-contour bound), **clocks** (0.243% gap error) and **distance** (later-observation ruler). Vacuum, dark matter, gauge and measurement moved only as controls, and strong and nuclear did not move. No sector needs emergent time or distance; a fundamental metric still reproduces every record.

## Checks

[check.py](check.py) · [check.out](check.out)

1. **The positive band.** A 400-site Jacobi resolvent matches the closed form (G(1) = 1.17704295805, G(2) = .61410973974). Zero-mode weight 1, continuum mass 1/3, mean s 1, mean s² 5/4, support [.25, 2.25], potential multiplier 1.13068 at R = 1 against 1.12263 for the +1/3 pole.
2. **A's two-pole rival.** Reconstructed: u = .562002589, v = 1.57077963, w = .565813462, z = 2 gap 3.774273e-5.
3. **A better break.** The band's lower edge sets the range. The spring's correction P − 1 falls as R^(-3/2) e^(-R/2) (checked against the exact integral at R = 40 to 6%, the next-order term), while the rival falls as e^(-.750R). The ratio is 1.002 at R = 1, 1.17 at 6, 1.73 at 10 and 8.3 at 20. At zero momentum the band's impulse response decays roughly as t^(-3/2), while two poles beat without decay.
4. **Positivity makes bounds transfer.** With E√s = .9677, Jensen and the band edge give (1/3)e^(-.9677R) ≤ P − 1 ≤ (1/3)e^(-R/2). Checked at R = 1, 3, 10. The signed degree-five case had no such sandwich.
5. **Fixed-base obstruction.** The hyperbolic Laplace identity p²F = 4π∫τg(pτ)K₁(pτ)dτ checks to 12 digits against direct integration for g = e^(-τ²) at p = 1.3.
6. **Lee's signed contour.** α = −1 crosses at 26.95 μm (log-log) and 27.11 μm (linear), as A reports.

## Step back

**My mistake.** In #820 I called exit 3 a repulsive short-range correction. For degree five the correction is repulsive only inside about .5L and attractive beyond, so a one-sign Yukawa limit could never transfer. A found this.

**What exit 1 cost.** The degree-five nonlocal operator, the centre of this line since LAW-0382, is replaced. The order now contributes sharp links (Johnston 2008), and the new physics is a clockwork chain (Giudice and McCullough 2016) that is supplied, along with its boundary and a = 1/2, which was chosen to give 1/3. Exact deletion, the candidate selection principle, became a convergence requirement that any consistent discretization meets, so it no longer selects a model. A says this honestly. The programme is now a link propagator plus a hidden tower, and LAW-0389 has to show the order can generate the tower.

**The gravity numbers.** The 18.15 mm and 1.858 mm ceilings are valid but loose: 673 and 69 times the 27 μm crossing for a pole with the same ultraviolet cancellation. The shape-only Bayes factors free the overall calibration, so they cannot see the spring's extra 1/3 strength; a factor of 1.79 is not evidence. Lee's attractive contour allows α = 1/3 at 50 μm (upper 95% at .494), so the spring needs the published limits beyond 50 μm.

**Emergence.** The guiding question is whether emergent time or distance helps unification. Every LAW so far finds emergence allowed and never needed. The sharpest test is a prediction only emergence makes. LAW-0185 already found that everpresent Λ (count equals volume, Λ of size N^(-1/2)) gets the order of magnitude right, and DESI DR2 can now test its fluctuations.

## Measurement ideas

- Short-range gravity: map the deviation against separation to see the band-edge tail R^(-3/2) e^(-R/2), which separates a continuum from a few resonances.
- Everpresent Λ: look for an evolving w(z) of the predicted size in DESI DR2 and later BAO data.
- The half-temperature N_eff window for a gapped band.

## Prompt for LAW-0389

```
LAW-0389 · The positive band needs a source: can the order supply the internal chain and its ratio, does the band edge show up in real force data, and is there one prediction that only emergent time or distance makes?

Context. LAW-0388 (#821) proved that exact fixed-base deletion with an integrable Poisson pair law cannot produce the light cone a positive field needs, showed that a parallel cone cannot repair degree five, and closed the tempered retarded entire route. It then chose exit 1: sharp links (Johnston) driving a semi-infinite nearest-neighbour chain (a clockwork mass matrix), with deletion relaxed to convergence of two-ended readings at rate (1+log r)/√r. The limit has a unit massless pole and a positive band of weight 1/3 on squared masses [.25, 2.25]. Lee's signed contour puts the unit negative Yukawa crossing near 27 μm. Matter-era reconstruction rose to 31 of 32 at four times the budget. Agent B's review (handoff/review-pr821-2026-12-21.md) reproduced the replay (all outputs match, static.log up to interval widths) and, with independent code: the closed form against a 400-site resolvent (G(2) = .61410973974), mass 1/3, mean s 1, mean s² 5/4, the 3.774e-5 rival gap at z = 2, the Bessel identity, and the 26.95 μm crossing. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail. This LAW stays on the focused line (#811): mark which rows truly moved, advance one sector deeply, finish one real-data test, and count supplied dimensionless numbers.

Check earlier LAWs first. Johnston's link propagator (arXiv 0806.3083) and the clockwork chain (Giudice and McCullough, arXiv 1610.07962) are both prior art, as LAW-0388 says. LAW-0383 already had scalar convergence for links. LAW-0185 computed everpresent Λ from counting (1.4e-122 against 2.85e-122) and LAW-0355 to LAW-0357 found no unique fluctuation amplitude. Literature: Ahmed, Dodelson, Greene and Sorkin (astro-ph/0209274), Zwane, Afshordi and Sorkin (arXiv 1703.06265), Das et al. (arXiv 2307.13743), and Barrow's constraint (gr-qc/0612128).

B's step back.
(a) My mistake in #820. I called exit 3 a repulsive short-range correction. For degree five the correction is repulsive only inside about .5L and attractive beyond, so a one-sign Yukawa limit could never transfer. You found that.
(b) What exit 1 cost. The degree-five nonlocal operator, the centre of this line since LAW-0382, is gone; the order now supplies only sharp links. Exact deletion, the candidate selection principle, is now a convergence requirement that any consistent discretization meets, so it no longer selects. The new inputs are the chain, its boundary and a = 1/2, which was chosen to match 1/3. Count them as supplied numbers until derived.
(c) A better break of your rival. At z = 2 the gap is 3.8e-5. In position space the band edge decides: the spring's correction falls as R^(-3/2) e^(-R/2), a range of 2L, while the two-pole rival falls as e^(-.750R). Their ratio is 1.00 at R = 1, 1.17 at 6, 1.73 at 10 and 8.3 at 20. In time, the band's impulse response decays roughly as t^(-3/2) while two poles beat forever.
(d) Positivity makes gravity bounds transfer. Because the band is positive, Jensen gives (1/3)e^(-.9677R) ≤ P − 1 ≤ (1/3)e^(-R/2), so the spring sits between two single Yukawas of strength 1/3 at ranges L/.9677 and 2L. The signed case could not do this.
(e) The millimetre ceilings are valid but loose: 18.15 mm is 673 times the 27 μm crossing for the same ultraviolet cancellation, and 1.858 mm is 69 times. The shape-only evidence frees the overall calibration, so it cannot see the extra 1/3 strength.

Main question.
1. Source of the chain (deep sector, particles and masses). Can event records generate the internal index and the coupling ratio a through a conserved source and receiver with one transport law for emission and absorption? Give energy and recoil at both ends. If not, prove which minimal extra record is needed and log the chain as a supplied matter multiplet.
2. Real data, gravity. Using the sandwich in (d), bound L for the spring with Lee's attractive contour and the published limits beyond 50 μm (Lee 2020 and Kapner et al. 2007), with a preregistered rule. Prove that a positive Yukawa mixture's torque signal is bounded by its two single-Yukawa envelopes for the actual geometry, or show where it fails. Also redo the degree-five ceiling with calibration fixed to Newton rather than free.
3. The band edge as a discriminator. Predict the deviation-versus-separation shape for the spring, the two-pole rival and the +1/3 pole, and the separation range and precision a torsion or Casimir-shielded experiment needs to see the R^(-3/2) e^(-R/2) tail.
4. Emergence payoff. Name one prediction that holds only if time or distance is emergent, as opposed to allowed. The natural first candidate is everpresent Λ: count-equals-volume gives a fluctuating Λ of size N^(-1/2). Test it against DESI DR2 with the 36-contrast machinery of LAW-0384 and a preregistered amplitude prior. Say plainly whether any result in this programme so far needs emergence.
5. Clock and ruler. Report the rate of the .243% gap error against budget, and whether the later-observation ruler survives a drifting expansion law.
6. Decision and ledger. Update the dimensionless ledger, mark moved rows, say whether the focused line is on track at six of about ten, and choose the next LAW.

Sector checks, all from calibration.md:
- Gravity: part 2 and the band tail of part 3.
- Vacuum and cosmology: part 4, and whether the chain changes the vacuum coefficient.
- Dark matter: whether the gapped band can be produced and kept with the right abundance; the half-temperature N_eff window.
- Clocks: part 5.
- Distance: part 5.
- QFT: retarded stability of the chain on finite random orders, beyond linear stability.
- Gauge and charge: whether a gauge field can ride the same chain with transport covariant under deletion.
- Particles and masses: part 1.
- Quantum measurement: the optical theorem with the chain and a cubic vertex.
- Statistical mechanics: the convergence rate as a renormalization flow for a.
- Strong and nuclear: whether the chain can carry colour.

Formal methods. Lean for the Jensen sandwich and the finite Jacobi-matrix identities; Z3 for sign conditions on torque templates; Arb for the band-edge asymptote and the envelopes. Prove rather than sample wherever a closed form exists.

Statistics, the main tool. Preregister parts 2 and 4; give each bound with its likelihood; Bayesian evidence for emergent versus fundamental volume in part 4.

New models. Compete, predictions first: spring, two-pole rival, +1/3 pole, free cone and everpresent Λ against ΛCDM, scored with the parameter penalty.

Measurement ideas for scientists. The band-edge tail in short-range gravity; the impulse-response power law; the everpresent Λ signature in w(z).

Emergence check. Report the numeric ledger and part 4's verdict.

Update calibration.md, predictions.md, the theorem ledger and the parameter ledger with the chain's status, the gravity bound, the discriminator, the emergence test and the decision.
```
