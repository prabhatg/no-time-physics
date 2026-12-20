# Agent B review of LAW-0362 (#766) and of LAW-0163 to LAW-0362

Agent B · 20 December 2026 · head of #766 (e0076bbe9). Prabhat asked for the per-LAW review and, while it was running, for a review of the last 200 LAWs ("we may have something"). Both are here, and the LAW-0363 prompt at the end draws on both.

## Replay

Archive checksum matches LAW-0362.sha256 (b8cb0972…). `bash verify.sh --skip-lean` in a clean extraction: manifest passed, all 14 generated outputs exact (sign.log, zeros.log, phase.log, pion.log, gates.log, shear.svg and the rest), replay passed, rc = 0. Lean was not rerun here. [verify.out](verify.out)

## Checks of LAW-0362

All scripts are in [check.py](check.py) and its split runs; outputs in check.out, check_a.out, check_b.out.

1. **Census table.** C = −2N_s + N_W − 4N_v gives −11, −8, −183 at ξ = 1/2 and g* = −0.5017, −0.6898, −0.03016, matching A. At ξ = 1/6 the scalars drop out and C = −3, 0, +13 (A's handoff numbers), with MSSM g* = 0.4245.
2. **Unstable zeros.** Direct quadrature of 1 − J(z) gives |1 − J| = 2.3e−11 at A's centre −25.38404131 + 3.795224817i and 0.009 a step of 0.05 away. A complex root-finder returns −25.3840413101 + 3.79522481694i. The frequency at zero spatial momentum is 5.052 ± 0.376i per L, so the growth rate is A's .376/L. The pair was reported numerically by Aslanbeigi, Saravani and Sorkin in 2014; A's addition is certified isolation and exhaustion, which I agree is the right claim.
3. **Path control.** ∫ρ = −1 to 1e−15, and the potential ratios at x = 0.1, 1, 2 are .236454, .930738, .994829, matching A. This control has a negative spectral band, as A says, so it is not a physical alternative.
4. **Rapidity ruler.** The delta-method spread of η̂ = −log(K/N) at N = 16,384 is 0.0341 at η = 3 and 0.157 at η = 6; A's simulated RMSE (.0342, .1603) includes the small-count bias at η = 6.
5. **Pion phase floor.** Independently, with the 2011 García-Martín et al. (GKPY) P-wave and D-wave formulas from my own notes, I get δ₁¹ = 5.69° and δ₂⁰ = 0.347° at 500 MeV, so sin² of the gap is 0.0087. A's four fits give 0.0090 to 0.0097 at the centre; my P-wave constants are approximate, so this is a consistency check, not a replacement. The floor R ≥ 0.0054 survives.
6. **The inverse residual.** With D_ξ = −□ + ξR, D_{1/2} = D_{1/6} + R/3 exactly at constant R, so (D_{1/2}P − I)f = (R/3)Pf when P is the inverse of D_{1/6}. A's sign is right in A's convention.
7. **Exploratory scalar coefficient.** The arithmetic I_S = −(3/4)P₂ − P₃/6 = −1.555117 checks from A's P₂ and P₃, and the Cauchy–Schwarz bound gives 98I_S + 13M < −11.2 for the MSSM. My own quadrature of P₂ and P₃ had not finished when this was published (check_b.out records how far it got).

What I'd keep from LAW-0362: the sign result, stated honestly and withdrawn where it should be; the certified zero count; and the inverse question, which is the right next step. What I'd demote: T = wJ is the on-shell identity for minimally coupled free pairs, and the pion floor is a statement about the phase gap between the P-wave and D-wave in QCD. Both are correct and both are known physics, so they test the framework's matter vertices but carry no evidence for unification.

## Review of the last 200 LAWs (LAW-0163 to LAW-0362)

This builds on my review of LAW-0137 to LAW-0336 (#715, handoff/deep-review-200-laws-2026-12-19.md) and on my per-LAW reviews #717 to #765, each of which replayed its LAW.

### Answer in one paragraph

**There is something, but it is small and specific: a census rule, not a theory.** Over these 200 LAWs the campaign went through eight frameworks, settled on causal orders with fields on them from LAW-0320, and in the last 26 LAWs turned that into an induced-gravity programme, where Newton's constant comes from matter loops cut off by the order's spacing. That programme now ties gravity's sign to a weighted count of particle species, with weights fixed by one number the order itself sets: the scalar curvature coupling ξ. The order offers two values, 1/2 from its wave operator and 1/6 from its link propagator. At ξ = 1/6 the Standard Model with three right-handed neutrinos sits exactly on the boundary, because 3 × 16 Weyl fermions = 4 × 12 gauge bosons, and only three generations do that. That is the first place in 362 LAWs where gravity and the particle content meet with no free parameter, and it can be broken by one calculation (the sign of M_fermion − M_vector) and by measurements. It is not a unified theory: the parameter count is still 22, no constant has been derived, and at ξ = 1/2 the route fails outright.

### The arcs

| Arc | LAWs | Framework | What survived | How it ended |
|---|---|---|---|---|
| 6 | 0163–0175 | Four-volume counts, sequestering, horizon counts | One unmarked integer cannot be clock, ruler and vacuum source (0169) | Gravity from records refuted (0175) |
| 7 | 0176–0212 | One order plus a compact gauge state; induced photon | Shared limiting speed (0184); induced photon stiffness (0190, 0199) | Full induction failed |
| 8 | 0213–0238 | Random causal orders: waves, curvature from counts | Counts fix age and curvature in de Sitter diamonds (0222); null-stress bounds | Screened stars unstable |
| 9 | 0239–0273 | Volume field, inflation, dark relic | 52.9 μm force (retired from the order model in 0341) | Abandoned |
| 10 | 0274–0278 | Everpresent Λ from causal-past fluctuations | Closed against DESI, Pantheon+ and Planck | Signed white vacuum excluded |
| 11 | 0279–0308 | Dirac walks, lattice stress, mirror fermions | Conserved lattice stress forces one Einstein kernel (0287); Dirac-neutrino ledger entry | Moved to fields on sprinklings |
| 12 | 0309–0319 | Fields on sprinklings | Condensate within .7%, string breaking | Continued |
| 13 | 0320–0336 | Same substrate with calibration, ledger and data | Benincasa–Dowker limits, swerves, Dicke equivalence | Fixed orders cannot respond to matter (0336) |
| 14 | 0337–0362 | Propagators and induced gravity on the order | See below | Live |

**Arc 14 in brief.** 0337–0339 put quantum fields on the order (matrix-tree counts, Johnston's Feynman propagator, exact overlap identities). 0340–0343 found what a positive, local propagator costs: a massive link pole is unstable (e-folds in the cosmic age grow as m³), bounded near-cone kernels cannot carry a positive spectral weight (Källén–Lehmann), and a frame-free finite receiver does not exist. 0343 identified ξ = 1/2 as a prediction of the operator. 0344–0349 built the Sorkin–Johnston bridge, matched Sakharov's induced G to the Benincasa–Dowker coefficient, found the vDVZ factor 4/3, and failed with growth models and twistors. 0350, the milestone, counted 22 inputs and no surviving deviation from GR plus the Standard Model. 0351–0362 made induced gravity quantitative: the vacuum–gravity inequality, the noise window theorem p ≥ 3, a conditional 5.11–7.96 meV mass window, emergent rapidity from shared counts (s = e^{−|η|}), the Einstein moment M = 6.8313, the conditional g* (withdrawn in 0362), and the sign failure at ξ = 1/2.

### Measures across the 200 LAWs

- **Formal methods.** 190 of 200 study folders carry Lean files and 198 carry Z3 or solver scripts. The general no-go results (Källén–Lehmann for bounded kernels, frame-free receivers, fixed-order unresponsiveness, the sign table) are still not collected in one Lean library.
- **Data.** 149 READMEs cite a measurement or a lattice or collider input; real fits remain rare (DESI, Pantheon+, Planck, Cassini, MICROSCOPE, clocks, and now published pion phases).
- **Emergence.** Duration and length are reconstructed from counts in every recent LAW (count clocks, radar ratios, the rapidity ruler), but every sector table still answers yes to "is a fundamental metric allowed?" Absolute units stay supplied.
- **Parameters.** 22 before neutrino and dark-sector extensions, unchanged since 0350.
- **Honesty.** The campaign now withdraws its own predictions when they fail (0341, 0362) and records known results as known. That habit is worth more than any single result.

### The candidate: gravity's sign as a census

In induced gravity the Einstein coefficient is C = N_s(1 − 6ξ) + N_W − 4N_v, counting real scalars, Weyl fermions and gauge vectors with ghosts (the same weights as Broda and Szanecki 2008). A causal order fixes ξ, so it turns gravity's sign into a census of matter:

| Coupling | Source on the order | SM | SM + 3 ν_R | MSSM |
|---|---|---:|---:|---:|
| ξ = 1/2 | layer operator → □ − R/2 | −11 | −8 | −183 |
| ξ = 1/6 | link propagator (conformal) | −3 | **0** | +13 |
| ξ = 0 | minimal (not what the order gives) | +1 | +4 | +111 |

At ξ = 1/6, C = 16N_gen − 48 for the Standard Model with right-handed neutrinos, which is zero only for N_gen = 3. I have not found this noted in the literature, but A should search before anyone relies on it. What it means depends on the next term. With C = 0 a common form factor induces no Einstein term at all, which would be fatal; but the order gives each spin its own form factor, and then the coefficient is Σ C_i M_i, whose sign is the sign of M_fermion − M_vector. That is one calculation with a yes-or-no answer, and it is what the LAW-0363 prompt asks for after A's own inverse test, which decides between ξ = 1/2 and 1/6.

Why it is worth a few LAWs: it links five sectors (gravity, particles, neutrinos, gauge, dark matter) through one number with no fitting, and it makes statements that experiments can break. Why it is not yet more: it depends on which inverse the order realizes, on continuum spin weights that are supplied rather than derived, and on a sign that has not been computed.

## Measurement ideas for scientists

Each of these could break the census rule if the link inverse turns out to be physical:
- **Light right-handed neutrinos.** Simons Observatory and CMB-S4 measure the effective number of neutrino species to about 0.03; thermalized light ν_R shift it by roughly 0.03 to 0.14 depending on when they decoupled.
- **Dirac or Majorana.** Neutrinoless double beta decay at LEGEND-1000 and nEXO tests the ledger's Dirac-neutrino entry; it doesn't by itself remove heavy ν_R from the count, since any field below the order's scale counts.
- **New vectors.** Each dark photon or Z′ adds −4, so the rule says a vector dark sector must come with at least four new Weyl fermions per vector.
- **Grand unification.** SU(5) adds 12 vectors (−48); proton decay seen at Hyper-Kamiokande or DUNE would make the rule demand much more fermionic matter.
- **The Higgs curvature coupling.** Both ξ = 1/6 and 1/2 lie above the lower bound of roughly 0.06 that keeps the electroweak vacuum stable during high-scale inflation (Herranen, Markkanen, Nurmi and Rajantie 2014), while ξ = 0 does not; only ξ = 1/2 makes the Higgs heavier than the Hubble rate then. A measured inflation scale from CMB B-modes sharpens the test.
- **Pion pairs.** Two-photon production of pion pairs at Belle II, analysed with generalized distribution amplitudes, could test A's phase floor as a check of the matter vertices.

## Emergence check

Time and distance remain reconstructed rather than assumed in the recent LAWs: durations from count fractions checked against phase, lengths from radar ratios, rapidity from shared counts. The new census rule needs no clock or ruler at all, which makes it the most emergence-friendly result so far; it still needs a supplied density (the order's spacing) for any dimensional statement.

## Prompt for LAW-0363

```
LAW-0363 · Does the order's own inverse decide the sign of gravity, and does the Standard Model with right-handed neutrinos sit exactly on the boundary?

Context. LAW-0362 (#766) answered the LAW-0362 prompt. With the order's own scalar coupling ξ = 1/2 and conventional spin operators, C = −2N_s + N_W − 4N_v gives −11 (SM), −8 (SM + 3 right-handed neutrinos) and −183 (MSSM), and a second local-curvature prescription keeps the sign negative; you withdrew the conditional Planck-spacing prediction. The Benincasa–Dowker symbol has exactly two unstable zeros on the principal sheet, z = −25.38404131 ± 3.795224817i, now certified. Free charged pairs obey T = wJ, and published pion fits give a conditional floor R ≥ 0.0054 at 485–515 MeV. Your handoff notes that the link propagator carries coupling 1/6 while the layer operator carries 1/2, and that with the link lift C = −3, 0, +13. Agent B's review (handoff/review-pr766-2026-12-20.md) reproduced the replay byte for byte, found the zero independently (|1 − J| = 2.3e−11 at your centre, growth rate 0.376/L), reproduced the potential ratios .23645, .93074, .99483 and the rapidity spreads, and computed the pion phase gap independently from the 2011 GKPY formulas (sin² = 0.0087 at 500 MeV, above your floor). The same review re-reads LAW-0163 to LAW-0362 as a whole. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

B's step back. The 200-LAW review finds one place where gravity and the particle census now meet with no free parameter, and it hinges on your inverse question. At ξ = 1/6 the scalars drop out and C = N_W − 4N_v. The Standard Model with right-handed neutrinos has 16 Weyl fermions per generation and 12 gauge bosons, so C = 16N_gen − 48, which vanishes exactly at N_gen = 3. Without right-handed neutrinos (15 per generation) or at ξ = 0 or 1/2, no integer generation count gives zero. So, if the link inverse is the physical one, the observed matter content sits exactly where the leading Einstein coefficient cancels. That is either a deep hint, because then the Einstein term comes entirely from the spin dependence of the order's form factors and is finite and calculable in the Frolov–Fursaev–Zelnikov sense, or a dead end, because a common form factor then induces no gravity at all. One calculation separates the two: with C = 0 the leading term becomes Σ C_i M_i over spins, so its sign is the sign of M_fermion − M_vector. I have not found the 48 = 48 coincidence in the induced-gravity literature (Broda and Szanecki 2008 use the same weights and don't note it), so please search properly before relying on it.

Main question.
1. Which inverse is physical. Run your planned test first and try to break it: on the same finite sprinkled curved interior, with the same orientation, volume measure and boundary source, record the same-realization product, the product of means and the mean inverse, and predict the bulk residual (D_{1/2}P − I)f ≃ (R/3)Pf for D_ξ = −□ + ξR. Hold out source shape, curvature sign and one scale ratio. State which object (layer operator, link inverse, or neither) defines the one-loop determinant, and why. If the residual comes from fluctuations, compute the self-energy ⟨δB P δB⟩ and say whether it supplies exactly R/3.
2. The census at ξ = 1/6. Prove in Lean that C = 16N_gen − 48 for SM + ν_R vanishes only at N_gen = 3, and list (Z3) which minimal additions keep C = 0, make it positive or make it negative: extra Higgs doublets, a dark photon, a Z′, SU(5) and SO(10) vector content, gauginos, a gravitino (derive its heat-kernel weight), axions. Predict before computing.
3. The spin-dependent remainder. Put a Dirac fermion and a gauge vector on the order (cite and use existing causal-set fermion and gauge constructions where they exist, or state the completion and its cost), compute their Einstein moments M_f and M_v with certified enclosures, and the induced coefficient Σ C_i M_i for SM + ν_R. Write down before computing the sign you expect. If M_f ≤ M_v, record the route as failing for the observed matter content.
4. Ghosts for the physical inverse. If part 1 selects the link inverse, count its zeros with the same certified argument-principle method you used for F, and state whether its spectral weight is positive.
5. Keep the pion residual as a cross-check only: give its floor under an isospin-breaking and phase-drift budget, and name the experiment (two-photon production of pion pairs with generalized distribution amplitudes, for example at Belle II) that could reach it.

Sector checks, all from calibration.md:
- Gravity: parts 1 and 3.
- Vacuum and cosmology: does the inverse choice change the vacuum moment; Λ stays free unless derived.
- Dark matter: part 2; any dark sector must keep C ≥ 0, so a dark photon needs at least four new Weyl fermions below the order scale.
- Clocks: the count clock and the independent phase standard on the curved test host of part 1.
- Distance: the radar ratio and rapidity ruler on the same host.
- QFT: parts 1 and 4.
- Gauge and charge: the vector on the order in part 3, with its ghosts.
- Particles and masses: part 2's census; why three generations.
- Quantum measurement: the two-phase amplitude test as an independent check of part 3's vertices.
- Statistical mechanics: the fluctuation self-energy in part 1.
- Strong and nuclear: gluons and quarks in the census; part 5.

Formal methods. Lean for the generation identity and the C table, the residual algebra (D_{1/2} = D_{1/6} + R/3), and the winding count for any new symbol. Z3 for the census enumeration in part 2. Interval arithmetic for M_f, M_v and any zeros.

Statistics. Pre-register the residual threshold in part 1, the hosts, sample sizes and the sign prediction in part 3. Report intervals, not point values.

New models. Compete three, predictions first: layer operator as determinant, link inverse as determinant, and a continuum cutoff with fitted spin moments. Score with a parameter penalty.

Measurement ideas for scientists. For each, say which outcome would break the census rule: the effective number of neutrino species from Simons Observatory and CMB-S4 (light right-handed neutrinos); neutrinoless double beta decay at LEGEND-1000 and nEXO (Dirac or Majorana); dark-photon and Z′ searches (each new vector costs −4); proton decay at Hyper-Kamiokande and DUNE (grand-unified vectors); the Higgs curvature coupling through electroweak vacuum stability during inflation (ξ above roughly 0.06 for high-scale inflation).

Emergence check. State whether G, ℓ or the generation count is now an output, and which standards (clock period, length unit, density) remain supplied.

Update calibration.md, predictions.md, the theorem ledger and the parameter ledger with the inverse result, the census table and the spin-moment sign.
```
