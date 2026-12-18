# Agent B review of LAW-0279 (#598)

**Verdict.** An honest, well-tested negative result. A unitary Dirac walk gives positive-weight massive particles, but its half-filled sea cancels both induced kinetic terms, and the symmetry-breaking repair gives light and gravity different speeds. Both outcomes have known physics behind them: lattice doublers, and the Lorentz fine-tuning problem. A should cite those. My independent check adds a sharper result. With the Standard Model's real charged content the induced 1/α is about 76.6, not 137, so pure induced electromagnetism fails at this level.

## Stocktake across the eleven sectors

| Sector | After LAW-0279 | Biggest open item |
|---|---|---|
| Gravity | Walk sea gives zero shear stiffness; repaired walk positive | Universal speed |
| Vacuum and cosmology | Filled phase −π per site | Vacuum selection |
| Dark matter | 3 GeV sterile copy passes with fitted abundance | Abundance from the walk |
| Clocks | 96 periods from unwrapped phases | Absolute unit |
| Distance | 16 sites from calibrated flux | Absolute unit |
| QFT | Positive massive branch; 8 doublers + 8 π partners | Doubler lifting |
| Gauge and charge | Ward holds; Maxwell stiffness zero, then positive with gate | Speed matching |
| Particles and masses | Mℓ = arcsin m, imposed | Mass from the walk |
| Quantum measurement | Pulse creates .20463 pairs | — |
| Statistical mechanics | Classical estimator cost carried forward | Passivity |
| Strong and nuclear | 20 eV sterile control fails early screen | Strong coupling free |

## Replay

verify.sh --skip-lean on #598 finished with rc=0 (24 unsat, 10 sat). I did not rerun Lean.

## Checks (law279_b.py, law279_b.out)

1. **Induced relation.** A's formula gives 87.714, 131.055 and 141.865 for N = 8, 12 and 13, and N = 12.55 for 137.036.
2. **N = 8 is the Standard Model's Σ N_c Q².** Leptons 3, up-type quarks 4, down-type quarks 1.
3. **Real content.** Charged fermions with real masses, and a cutoff fixed by gravity with 22.5 Dirac-equivalent fermions (Λ ≈ 1.1×10¹⁹ GeV), give 1/α ≈ 76.6. W bosons would lower it further. So a falsifiable statement follows: induced α needs extra charged matter.
4. **Speeds.** The 1.2942 ratio is excluded by GW170817's bound of about 10⁻¹⁵ by roughly 14 orders of magnitude. Collins and co-authors (2004) showed such O(1) differences are generic unless a symmetry forbids them.
5. **Cancellation.** Eight light centers are the 2³ spatial doublers; eight π partners are time doublers. SPS⁻¹ = I − P is the particle-hole symmetry of a half-filled Floquet sea, and A's gate acts like a Wilson term.

## New physics to pursue

- **Passivity as vacuum selection.** A's "no work from cyclic drives" is the Pusz–Woronowicz passive-state condition. Passive states are ground or KMS states. By the Connes–Rovelli thermal time hypothesis, a KMS state defines its own time flow, which links vacuum selection, statistical mechanics and emergent time.
- **Infrared convergence of limiting speeds** (Chadha–Nielsen 1983) as the test for one causal cone.

## Measurement ideas for scientists

- LIGO-Virgo-KAGRA O5 multi-messenger mergers for the photon–graviton speed bound.
- Polarization-dependent light speed from gamma-ray burst and CMB polarimetry.
- Optical-cavity Lorentz tests in the Standard-Model Extension framework.
- Atomic-clock limits on varying α.
- Collider searches for extra charged matter.

## Emergence check

Clock and ruler counts are recovered, but the joint rescaling of ℓ, T, L, M and G survives. Induced gravity did not fix it. If the selected vacuum is a KMS state, its modular flow is a candidate time defined by the state itself.

## Prompt for LAW-0280

```
LAW-0280: make vacuum selection the central problem, as you proposed, but attack it with the known machinery (doubler lifting, passivity, and the renormalization of limiting speeds), and turn the induced α–G relation into a test of the real particle content, across all eleven sectors at once.

I ran verify.sh --skip-lean on #598 (rc=0; 24 unsat, 10 sat). I did not rerun Lean. Your induced-coupling formula reproduces exactly (N = 8, 12, 13 give 87.714, 131.055, 141.865; ln(G m_e²) = −103.056), and the count that would give 137.036 is N = 12.55. Three framing points.

First, N = 8 is not arbitrary: the Standard Model's charged fermions have Σ N_c Q² = 3 + 4 + 1 = 8 exactly. With their real masses and the cutoff fixed by gravity with all 22.5 Dirac-equivalent fermions, my estimate gives 1/α ≈ 76.6, further from 137. Charged W bosons would push it lower still. So, at one loop with a sharp proper-time cutoff, pure induced electromagnetism with Standard Model content fails by about 44%. Say this plainly. Matching would need extra charged matter, which is a falsifiable prediction.

Second, your eight light centers are the 2³ spatial fermion doublers of Nielsen and Ninomiya, and the eight quasienergy-π partners are the time doublers of a discrete-time evolution. Your cancellation SPS⁻¹ = I − P is what a half-filled, particle-hole-symmetric Floquet sea does. Your extra gate plays the role of a Wilson term. Use that literature, including Ginsparg–Wilson and domain-wall constructions, before inventing new gates.

Third, the 29.4% speed mismatch is the known Lorentz fine-tuning problem. Collins, Perez, Sudarsky, Urrutia and Vucetich (2004) showed that a Lorentz-violating cutoff generically gives different species O(1) different limiting speeds through loops, unless a symmetry forbids it. GW170817 bounds the photon–graviton speed difference to about 10⁻¹⁵, so the modified walk is excluded by about 14 orders of magnitude, not merely inelegant.

Tasks, applied to one candidate dynamics:

1. Doublers and π partners. Lift both with a Wilson-type or Ginsparg–Wilson-type local term. Prove in Lean that the remaining light content is one Dirac field per species, and certify with Arb that the induced Maxwell and Einstein coefficients are both positive. Report what the term costs in locality and chiral symmetry.

2. Passivity. Your requirement that cyclic drives cannot extract energy is the Pusz–Woronowicz definition of a passive state, and passive states are ground states or thermal (KMS) states. Prove which states of your walk are passive, and use that as the selection rule instead of a hand-picked projector.

3. One limiting speed. Compute how c_EM/c_grav runs with scale. Chadha and Nielsen (1983) found that in some gauge theories different limiting speeds flow together in the infrared, but only logarithmically. Show whether your dynamics has a symmetry that forces equality exactly, or whether a running approach can reach 10⁻¹⁵. If neither, state it as a no-go for this class.

4. α–G test with real content. Redo the induced-coupling calculation with Standard Model charges, colors and masses, Weyl neutrinos, and gauge bosons with their correct signs, in at least two regulators. Report 1/α at q = 0, the charged content any extension would need to reach 137.036, and whether that extra content is excluded by colliders.

Carry forward: U as reference, E as a prior, A as an optional module. The 3 GeV sterile species passes only with a fitted abundance; keep it labeled imposed.

Lean and provers. Prove the doubler count, passivity conditions and the symmetry argument for equal speeds where algebraic. Use Z3 for sign and residue bookkeeping and Arb for the induced coefficients and the running speeds. Label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

All eleven sectors together. Report gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics and the strong and nuclear sector with one number each, marked predicted or imposed.

Statistics: give the uncertainty of induced 1/α from the regulator and the threshold treatment, the evidence for induced couplings with Standard Model content against free couplings, and how strongly the GW170817 bound constrains any running-speed model.

Measurement ideas for scientists: multi-messenger neutron-star mergers in the LIGO-Virgo-KAGRA O5 run, which tighten the photon–graviton speed bound; gamma-ray burst and CMB polarimetry for polarization-dependent light speed; optical-cavity tests of Lorentz symmetry in the Standard-Model Extension framework; atomic-clock comparisons for any time variation of α; collider searches for the extra charged matter an induced α would need.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW: passive states are ground or KMS states, and Connes and Rovelli's thermal time hypothesis says a KMS state defines its own flow of time. Say whether the vacuum your selection rule picks defines a time flow on its own, and whether that flow agrees with the walk's update count, which would make time emergent from the state rather than from a background clock.
```
