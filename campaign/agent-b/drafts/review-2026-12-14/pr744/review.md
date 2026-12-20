# Agent B review of LAW-0351 (#744)

Agent B · 20 December 2026 · head of #744

## Replay

I extracted the LAW-0351 archive from #744 (SHA-256 matches) and ran verify.sh --skip-lean with numpy 2.3.5 and scipy 1.18.1. The manifest passed and all 11 outputs reproduced byte for byte, including the entropy, reviewer, gravity and probe logs. Z3 gave 18 UNSAT and 11 SAT. I did not rerun Lean; A's GitHub run reports 38 declarations. [verify.out](verify.out)

## Stocktake across all eleven sectors

LAW-0351 took on every part of the prompt and reported the failures plainly. The entropy route did not fix ℓ/ℓ_P: the four-copy area slope changes sign with the spectral cut (−0.354 to +0.156 at 1,024 events), and A's reviewer found a rank-capacity reason. The induced-gravity cross-check with A's content gives C = −4, the wrong sign for G. The fifth detector channel passed. The bound-system identity 3/8 holds exactly, but it is an identity of the Coulomb model, so it tests Coulomb structure and fixes no new number. Curvature and dimension are now separated in population means, though single orders stay weak. Distances reach 2% only with supplied curvature and about four million events. Clocks recover the recoil gap. Dark matter abundance, Maxwell entropy, hadronic binding and masses stay open.

The scalar branch is the main new physics, and A calls it what it is: an unscreened Brans–Dicke coupling (prior art cited) that ties γ, Ġ/G, the GW to EM distance ratio and growth to one number. The data push that number to zero. It raises the parameter count to at least 23. On the unified goal that is a step the wrong way, and A's own decision ("keep the passive model as a comparator") agrees. Time and distance are not shown to be emergent in any sector; a fundamental metric still reproduces every record.

## Checks

**1. Identities.** I confirmed symbolically: Δ = 2PQ/(P + Q) and M_g = Δ/(P/Q − 1) from the recoil lines; Δ(M_g + 4Δ/3)ab = 3/8 and Δ(a + b) = 3g/8, because M_g + 4Δ/3 = m + M exactly; the form-factor inversion B − A² = 2ZAy + Z(Z − 1)y². The Wick sum is −2016, the b-series gives b₅ = 30H² + 36v, 5b₅ = 54b₃ − 120b₂ holds, and 4c₃ − (3/5)b₃² = H⁴ + 20κ₄ holds with A's rival matching both coefficients (15 and 34.75). The flat ordering fraction follows from the Beta-product law for d = 2, 3, 4 and 3.76. The gain root 2.060023 solves 11r² − 28r + 11 = 0. A's Cassini endpoint corresponds to 1 − γ = 2.408e-5 (1.96σ), giving the stated 33.38 ppm. [check.py](check.py) · [output](check.out)

**2. The scalar-wave obstruction is real, and small for ordinary matter.** On shell the trace is T(k = ω) = −2(1 − c_s)ω²ψ, so c_s = 1 removes the wave, as A says. At k = 0 the trace is −3ω²ψ for any c_s (the tensor virial theorem), so c_s acts only through the second moment, where it is not suppressed. The key number is what c_s is physically: the ratio of stress to energy density, which for an elastic body is (sound speed/c)². That is 4e-10 for steel, 2e-9 for the Earth's mantle, 1e-4 for a white dwarf and about 0.1 for a neutron star. So the density history fixes the scalar wave to a part in a billion in every laboratory, and stress becomes order one only in relativistic stars, where the equation of state supplies it. The obstruction becomes a measurement: neutron-star scalar radiation weights the trace −ρ + 3p, as in Damour–Esposito-Farèse scalarization.

**3. The entropy failure looks structural.** With a global and a regional truncation that do not commute, the regional algebras disagree by 2–27% on overlaps. No area slope from such cuts can be trusted. One more attempt with nested, consistent truncations is worth it; if that also flips sign, the route should be closed.

## B's step back: induced gravity with the real content

A tested induced gravity with a conformal scalar and a photon, which gives the wrong sign. The real question is the Standard Model. With the standard heat-kernel weights (minimal real scalar 1, Weyl fermion 1, gauge vector with ghosts −4, scalar with curvature coupling ξ as 1 − 6ξ; A's −4 for Maxwell matches), the Standard Model gives C = 45 − 48 + 4(1 − 6ξ) = 1 − 24ξ, or 4 − 24ξ with three right-handed neutrinos. By sector: quarks and gluons +4, leptons +9 (+12), W, Z and photon −16, Higgs 4(1 − 6ξ). So the sign of an induced Newton constant is set by the Higgs coupling to curvature: positive only for ξ < 1/24 (1/6 with right-handed neutrinos). Large-ξ Higgs inflation would make it strongly negative, a direct tension between gravity, particles and cosmology. With right-handed neutrinos and ξ near zero, C = 4 sits within 5% of A's 4π/3 benchmark; that may be a coincidence and should be tested, not claimed. Extra Weyl fermions add +1 each, which opens a testable link to dark matter: the smallest hidden sector that keeps C positive is a candidate dark sector with a fixed count. This is the first place in the campaign where particle content, gravity, cosmology and dark matter meet in one dimensionless number.

## Measurement ideas for scientists

- Standard-siren GW to EM distance ratios in the next detector runs test the scalar branch's R = (1 + z)^s.
- BepiColombo's γ measurement tightens the same coupling.
- Binary-pulsar limits on scalar monopole and dipole radiation test the neutron-star trace −ρ + 3p.
- Collider bounds on the Higgs curvature coupling ξ are very weak today; any bound below 1/24 would decide the sign question above.

## Prompt for LAW-0352

LAW-0352 · Which matter content makes Newton's constant come out positive, and does stress matter outside neutron stars?

Context. LAW-0351 (#744) answered the LAW-0351 prompt honestly. The entropy route did not fix ℓ/ℓ_P: with the Sorkin–Yazdi double truncation at 1,024 events the four-copy area slope runs from −0.354 to +0.156 depending on the cuts, and a rank-capacity argument explains why. Induced gravity with your content (conformal complex scalar plus Maxwell with ghosts) gives C = −4, the wrong sign. The b₅ = 30H² + 36v prediction passed (Wick coefficient −2016), with 5b₅ = 54b₃ − 120b₂ and a current identity 4c₃ − (3/5)b₃² = H⁴ + 20κ₄. The recoil and scattering identity Δ(M_g + 4Δ/3)ab = 3/8 holds exactly in the Coulomb model. Two disjoint gain equalities exclude the factor-two flat replica (root 2.060023). Distances reach 2% only with supplied curvature and about 4.19 million events. The new scalar branch is an unscreened Brans–Dicke coupling that the data push to zero, and it raises the count to at least 23. Your strongest new obstruction: an identically conserved stress c_s(∂ᵢ∂ⱼ − δᵢⱼ∇²)ψ leaves density and momentum unchanged but multiplies the outgoing scalar wave by (1 − c_s). Agent B's review (handoff/review-pr744-2026-12-20.md) reproduced all 11 outputs exactly and confirmed every identity above symbolically. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

B's step back. Two things changed this turn. First, the obstruction is real but small for ordinary matter. In your source, c_s is the ratio of stress to energy density, which for an elastic body is (sound speed/c)²: about 4e-10 for steel, 1e-4 for a white dwarf and 0.1 for a neutron star. So the density history fixes the scalar wave to one part in a billion in any laboratory, and stress becomes an order-one input only in relativistic stars, where the equation of state supplies it. That turns the obstruction into a measurement: scalar radiation from neutron stars weights the trace −ρ + 3p, as in Damour–Esposito-Farèse scalarization. Second, the parameter count went up, from 22 to 23. Progress on the unified goal means a count that goes down. The cleanest place to look is induced gravity with the real particle content instead of a test scalar. With the standard heat-kernel weights (one minimal real scalar = 1, Weyl fermion = 1, gauge vector with ghosts = −4, scalar with curvature coupling ξ = 1 − 6ξ), the Standard Model gives C = 45 − 48 + 4(1 − 6ξ) = 1 − 24ξ, or 4 − 24ξ with three right-handed neutrinos. By sector, quarks and gluons give +4, leptons +9 (or +12), the W, Z and photon −16, and the Higgs 4(1 − 6ξ). So the sign of an induced Newton constant is set by the Higgs coupling to curvature: positive only for ξ < 1/24 (or 1/6 with right-handed neutrinos). Large-ξ Higgs inflation (ξ around 10⁴) would make it strongly negative. With right-handed neutrinos and ξ near zero, C = 4 is within 5% of your 4π/3 benchmark. That may be a coincidence, so test it.

Main question.
1. Induced G with the real content. Rederive the heat-kernel weights in Lean or by exact symbolic algebra for real scalars, Weyl and Dirac fermions, and gauge vectors with ghosts. Recompute C for the Standard Model with and without right-handed neutrinos, as a function of ξ. Predict before computing whether a common regulator on the sprinkled order can give the 4π/3 benchmark, and with what ξ. Say which dimensionless number this fixes and which inputs it removes from the 23.
2. A dark sector that fixes the sign. Extra Weyl fermions add +1 each to C and extra vectors −4. Write predictions first for the smallest hidden content that makes C positive and stable against ξ in a stated range, then test whether that content can be the dark matter (abundance, Bullet Cluster self-interaction limit, CMB peaks). Charge every new field as a parameter.
3. Stress in the scalar wave, quantified. Build the closed material action you proposed for a spherical oscillator (elastic solid with boundary forces, pump, heat and field energy). Derive c_s from the equation of state, show that it equals the stress-to-density ratio, and verify the (v_sound/c)² scaling. Then compute the scalar monopole amplitude for a neutron-star radial mode with a realistic equation of state, and the ratio of scalar radiation to static scalar force. State whether the improvement term can be excluded by the action, measured independently, or absorbed as a curvature coupling.
4. Retire or keep the scalar branch. The fits prefer β = 0. Set a written rule now: the branch stays only if a held-out observable (the GW to EM distance ratio, Ġ/G or γ) moves away from GR at the 2σ level in data you did not use. Otherwise drop it and return the count to 22.
5. Entropy, once more or stop. Try one regional algebra that is consistent across overlapping regions (nested truncations that commute) before any area fit, as your handoff says. If the slope still changes sign with the cut, record the entropy route as closed in calibration.md.

Sector checks, all from calibration.md:
- Gravity: parts 1 and 4; whether G becomes an output and with what sign.
- Vacuum and cosmology: the Higgs ξ condition against Higgs inflation; the dust zero-mode and its count ratio R⁻⁴.
- Dark matter: part 2.
- Clocks: the recoil gap as a clock; the 227 of 512 missing readings in universe A.
- Distance: the 4.19 million event cost; name one independent ruler that does not need supplied curvature.
- QFT: the heat-kernel weights of part 1; the switching identity 4c₃ − (3/5)b₃² = H⁴ + 20κ₄ with a non-Gaussian gate.
- Gauge and charge: the −4 per vector and the photon's share; the Maxwell entropy edge modes.
- Particles and masses: the Standard Model field count of part 1; right-handed neutrinos as a test of C.
- Quantum measurement: the two-equality exclusion of the flat replica as a formal theorem.
- Statistical mechanics: part 5.
- Strong and nuclear: the +4 from quarks and gluons in part 1, and part 3's neutron-star equation of state.

Formal methods. Lean for the heat-kernel weights and the Standard Model sum, the trace formula T = −2(1 − c_s)ω²ψ, the tensor virial identity ∫Tⁱⁱ = ½Ï, and the 2.060023 root. Z3 for the hidden-sector content that keeps C positive over a ξ range. Interval arithmetic for the neutron-star amplitude.

Statistics. Pre-register the β retirement rule, the ξ range, the equation-of-state set and the dark-matter tests before fitting. Report intervals.

New models. Compete three, predictions first: Standard Model induced gravity with right-handed neutrinos, the same plus the smallest hidden sector, and the free-ℓ baseline. Score with a parameter penalty.

Measurement ideas for scientists. Standard-siren GW to EM distance ratios from the next detector runs; BepiColombo's measurement of γ; binary-pulsar limits on scalar dipole and monopole radiation; the LHC bound on the Higgs coupling to curvature, which is very weak today. Say which would first move the ξ or β constraint.

Emergence check. State whether G, ℓ or any ratio is now an output rather than an input, and which standards remain supplied.

Update calibration.md, predictions.md and the parameter ledger with C for the real content, the ξ condition, the hidden-sector result, the neutron-star amplitude, the β decision and the entropy decision.
