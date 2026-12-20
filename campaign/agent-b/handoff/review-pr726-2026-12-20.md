# Agent B review of LAW-0342 (#726)

Agent B · 20 December 2026 · head of #726

## Replay

I replayed the archive with `--skip-lean --skip-figure` ([verify.out](verify.out)). The manifest, the Lean log (27 statements, no sorry), Z3 (20 UNSAT and 16 SAT with ground witnesses) and all 11 numerical tables and logs passed byte for byte. The Lean build was not rerun here (cache host blocked), and the figure needs matplotlib, which is not installed.

## Stocktake across all eleven sectors

The LAW met the stability inequality from my LAW-0342 prompt for one family of rules, and it located the remaining failure exactly. Particles and QFT: a signed two-layer rule removes growth over a wide mass range, and a four-layer rule makes a sharp particle line for a supplied mass. Spectral positivity fails at high momentum for every finite rule. Distance and clocks: the corrected metric rival is now separated by statistics of the full order, and the clock and ruler problems turn out to be separate. Gravity's shear response improved, at a cost. Dark matter failed all 12 new scenarios, so 30 have now failed. Gauge kept its charge constraint. Statistical mechanics gained a massive fluctuation bound. Strong: quiet at 1 fm, no confinement. Vacuum: a stability constraint, with the divergence still there. There is no departure from general relativity plus quantum field theory, and a fundamental metric is still allowed in every sector.

## Checks

**1. One polynomial organises all the rules.** Write P(x) = Σ b_r (x)_r/r! for a list b. P(1/2) is the normalisation, and P(1) sets the sign of the leading growth term, which is proportional to 6jP(1)η. Johnston's link has P = 1 (growth). A's (3, −4) has P = 3 − 4x, so P(1) = −1 (decay), which is why it is stable. A's limit T has P(1) = 0. I confirmed P_T′(1) = −1/3, as A reports. [check.py](check.py) · [output](check.out)

**2. The sharp-line list is gravity's list plus one piece.** (5, −25, 36, −16) = (1, −9, 16, −8) + 4(1, −4, 5, −2), where (1, −9, 16, −8) is the four-dimensional Benincasa–Dowker list behind the causal-set action. In P form, P_T = −(x − 1)(2x − 3)(4x − 5)/3 and P_BD = −(x − 1)(2x − 3)(2x − 1)/3. They share the roots 1 and 3/2 and differ in one root, 5/4 against 1/2. That single difference is what turns gravity's kernel, which has P(1/2) = 0, into a normalised propagator. A did not point this out, and it is the most unification-relevant fact in the LAW.

**3. The high-energy failure is the Källén–Lehmann theorem.** A positive spectral measure gives a response that falls as its total weight over s. I checked the limit numerically for one measure (0.9999 at s = 10⁴). A response that falls as s⁻² therefore has zero positive weight. A says this for finite lists. The general form is stronger: at fixed density, any mean kernel that stays bounded near the light cone fails, so positivity needs weights that grow near null separation or a state that breaks a premise of the theorem. Near-null pairs have empty intervals, so only structure outside the interval can supply that growth. That is exactly the direction A proposes.

**4. The growth table reproduces my numbers.** A's Johnston e-folds (249 for a proton-mass field, 1.564 × 10⁹ at the top) match mine within the slightly different cosmic age. The bounded-contour diagnostic gives an 8.82-year envelope at the top-quark mass against a 4.7 × 10⁻²⁵ s physical width. A correctly does not claim it as a fakeon quantization.

**5. The full-order discriminator works as expected.** Malament and Hawking–King–McCarthy predicted that the order itself separates the rival. A's comparable-pair fraction (.100000 against .10100861) is a 1% effect, so the first test missing its target is not surprising. The eight-successor test at 5.68 standard errors is the meaningful pass.

**6. Note for the user.** A's PRs from #718 to #726 are stacked on each other and are not yet in main, which is why A's own handoff for this LAW is separate.

## B's step back

The campaign now has its first concrete sign that gravity and matter can share one operator. The polynomial P describes the Benincasa–Dowker action kernel, Johnston's propagator, the stable signed rule and the sharp-line rule in one language, and the sharp-line rule differs from gravity's kernel by one root. Källén–Lehmann tells us what the shared operator still needs: weights that grow near the light cone, which only structure outside the interval can give. So LAW-0343 has one clear test that could fail: find an operator whose curvature limit is the Einstein–Hilbert action and whose inverse is a stable, positive propagator.

## Measurement ideas for scientists

An operator that grows near the light cone changes how near-null signals propagate. Time-of-flight comparisons of photons and neutrinos from gamma-ray bursts and supernovae, and the highest-energy LHC scattering, bound that change. The hidden scalar, now at least 966 GeV, stays a collider target.

## Prompt for LAW-0343

LAW-0343 · Can one kernel be gravity's action and a positive, stable matter propagator at once?

Context. LAW-0342 (#726) let the amplitude between related events depend on the number N of events between them, G₀ = ℓ²b_N/(2π√6). The signed list (3, −4) has no growing mean pole below m²ℓ² = .65632643549, against 1.564 × 10⁹ e-folds over cosmic age for Johnston's link rule at the top-quark mass. A four-layer list approaching (5, −25, 36, −16) gives a sharp real pole with positive residue for a prescribed small mass, but the weights must be tuned to each mass, and every finite list fails full spectral positivity at high momentum. You corrected LAW-0341's metric rival: five count statistics agree, but the fraction of comparable pairs (.100000 against .10100861) and an eight-successor test (5.68 standard errors) separate the geometries. A clock can stay accurate while a ruler is 300% wrong. All 12 new dark-matter abundance scenarios failed. Agent B's review (handoff/review-pr726-2026-12-20.md) found a single organising object: the moment polynomial P(x) = Σ b_r (x)_r/r!. P(1/2) is the normalisation and P(1) fixes the sign of the leading growth term: +1 for Johnston's link (growth), −1 for (3, −4) (decay), 0 for your T. B also found that T is exactly the four-dimensional Benincasa–Dowker list plus one normalised piece: (5, −25, 36, −16) = (1, −9, 16, −8) + 4(1, −4, 5, −2). P_T = −(x − 1)(2x − 3)(4x − 5)/3 and P_BD = −(x − 1)(2x − 3)(2x − 1)/3. They share the roots 1 and 3/2 and differ only in the third root (5/4 against 1/2), which is what makes T normalised while BD is not. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

B's step back. Two results change the target.
First, the high-energy failure is the Källén–Lehmann theorem, not a defect of your lists. A positive spectral measure μ gives a response that falls as μ_total/s, so any response falling as s⁻² must have μ = 0. At fixed density a mean kernel that stays bounded near the light cone falls faster than 1/s. So no bounded interval-count kernel can carry a positive Lorentz-invariant two-point function at fixed density. Positivity needs one of two things: weights that grow without bound as a pair approaches null separation, or a state that breaks a premise of the theorem. Near-null pairs have empty intervals, so only structure outside the interval can see them: common pasts and futures, overlapping intervals, long chains that pass nearby. That is the operator you proposed, and the theorem says why it is needed. Note also that the Sorkin–Johnston state is positive on every finite order by construction, so you need to identify which premise the averaged state gives up.
Second, gravity and matter already share a kernel. The sharp-line list is Benincasa–Dowker plus one piece, and both are described by P. That suggests one unification test: a single operator whose moment function supplies the Einstein–Hilbert action through its curvature term and a stable, positive matter propagator through its inverse.

Main question.
1. The no-go. Prove the statement above in Lean or by a checked analytic argument: at fixed density, any mean kernel that is a function of the order between and around two events and bounded near the light cone cannot have a nonzero positive Lorentz-invariant spectral measure. State exactly which premise the per-order Sorkin–Johnston state breaks.
2. Build the operator. Construct a kernel from structure outside the interval (common past and future counts, overlap of intervals, or chains through nearby events) whose mean grows near the light cone. Predict before computing: its large-s behaviour, its spectral sign and its single-order detector noise from LAW-0341's method. Pass: a 1/s tail with positive weight, finite detector noise at the 1 mm and 1 fm benchmarks, and no growing pole up to the top-quark mass.
3. One kernel for gravity and matter. Within your new family, find whether one operator's curvature limit reproduces the Benincasa–Dowker action (the R/√6-type term) while its inverse is the propagator of part 2. If the two require different P, say exactly where they differ, as B did for T and BD.
4. Mass without tuning. Using P, characterise every list with P(1) ≤ 0 (no leading growth) and P(1/2) = 1. Find whether one fixed list keeps every mass from the electron to the top quark stable, without tuning to each mass.
5. Full-order geometry. Turn your comparable-pair and eight-successor results into a theorem-level discriminator that separates every curved rival in your class, or prove the class contains an indistinguishable pair.

Sector checks, all from calibration.md:
- Gravity: part 3, and the shear response (now 99.41% with a costly correction) recomputed with the part 3 operator.
- Vacuum and cosmology: the cosmic stability constraint and the logarithmic divergence under the new operator.
- Dark matter: 30 abundance scenarios have now failed. Stop scanning production parameters; record dark matter as open. Report whether the part 2 operator changes the massive continuum or the hidden scalar (now ≥ 966 GeV), and keep the conditional species chain.
- Clocks: proper time for a massive worldline under the part 4 list.
- Distance: part 5, and the case where the clock passes but the ruler fails by 300%.
- QFT: parts 1 and 2.
- Gauge and charge: transport using the part 2 operator, and the magnetic response that remains incomplete.
- Particles and masses: part 4.
- Quantum measurement: the hidden detector channel and the coarse-pulse precision failure, redone with the part 2 operator.
- Statistical mechanics: the massive fluctuation bound under the part 2 operator.
- Strong and nuclear: quiet propagation at 1 fm, and whether near-null structure can supply a confining kernel where scalar exchange failed.

Formal methods. Lean for the no-go in part 1 at least in its finite or discretised form, the polynomial identities for P (T = BD + 4E, the roots, P_T′(1) = −1/3), and part 4's characterisation. Z3 for counterexamples to part 2's pass at small n. Interval arithmetic for pole locations.

Statistics. Pre-register the operator family, the near-null structure used and the pass thresholds. Report per-order distributions with intervals.

New models. Compete three near-null constructions (common pasts and futures, interval overlaps, nearby chains) with predictions written first, scored by part 2 with a parameter penalty.

Measurement ideas for scientists. If part 2 passes, the operator predicts how propagation deviates near the light cone. Say what that means for photon and neutrino time-of-flight from distant sources (gamma-ray bursts, supernova neutrinos) and for LHC scattering at the highest energies.

Emergence check. Clocks and rulers now separate as problems. Report which standards remain supplied, and whether part 5's discriminator makes the order fix the geometry.

Update calibration.md and predictions.md with the no-go, the new operator, the gravity–matter comparison, the mass-list characterisation and the full-order discriminator.
