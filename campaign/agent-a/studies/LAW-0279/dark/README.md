# Can a neutral walk species be cold matter?

**Only with extra preparation assumptions in this test.** The free filled sea produces zero excitations. At the [parent launch](../../LAW-0278/dark/README.md) a neutral copy of the standard test coin costs 128700 times the available energy per parent to make a pair. A different coin can be cold enough, but fitting the population requires an independent production mechanism.

[Design](design.md) · [Additional control](extra.md) · [Lean](Relic.lean) · [Axioms](Relic.log) · [Calculation](check.py) · [Results](checks.log)

## Compact dispersion and preparation

Take the [shared step](../plan.md) with no gauge charge. The positive quasienergy ε in radians satisfies cos ε=cos θ D, D=∏cos kᵢ−∏sin kᵢ. By Cauchy–Schwarz on the last sine and cosine, |D|≤1. Thus θ≤ε≤π−θ throughout the zone. Use unwrapped energy ε/ℓ, subtract the negative sea, and impose no energy from the discrete drive. At 1/ℓ=10⁶ GeV and Eℓ=10⁻⁵, θ=asin(.6) gives a minimum gap of 643501 GeV against E=10 GeV. Extra valleys cannot lower it. An interaction using quasienergy modulo 2π or work from the drive requires different energy bookkeeping.

For lighter θ, externally promote a negative mode into a positive one at the same lattice momentum, so the particle and hole carry opposite momenta. There are two spin channels and four excitations per filled momentum cell. Use uniform promotion fraction f in the origin ball of physical radius P=1 GeV at a*=10⁻¹² in the thermodynamic limit. All other valleys are unexcited by choice. The density then is f C with C=4P³/(6π²). At most one pair comes from each parent. Opposite ordinary radiation can carry the remaining energy since twice the maximum excitation energy is below E. The walk alone specifies no branching probability.

Assume a collisionless continuation with fixed physical ℓ, p∝1/a, k=ℓp, M=θ/ℓ, e=ε/ℓ. This imports an expanding background and a momentum prescription. Symmetry under permutations and pairwise sign flips makes the integrated stress isotropic. Differentiating ρ=f C(a*/a)³⟨e⟩ gives dρ/d ln a=−3(ρ+pressure) with pressure obtained by replacing e by p·∂ₚe/3. This assumes kinetic stress and does not derive gravitational coupling.

## Bounds used for the test

Write r=|k|≤10⁻⁶. Then 1−D≤(1+r)r²/2 from the cosine product deficit and |∏sin kᵢ|≤r³/2. Conversely ∏cos kᵢ≤exp(−r²/2). For θ≤3×10⁻⁶ this gives ε<10⁻⁵ and .99999r≤ε≤1.00001√(θ²+r²), using the quadratic and quartic cosine bounds. Also (ε−θ)sin θ≤1−D and |k·∂D|≤r²(1+3r/2). Hence e≤M+1.00001|p|, e−M≤1.00001|p|²/(2M), and |p·∂ₚe|≤1.00001|p|²/M. With Pₐ=P a*/a the ball averages of |p| and |p|² are 3Pₐ/4 and 3Pₐ²/5. Therefore |w|≤1.00001(Pₐ/M)²/5.

Use ργ0=π²T⁴/15 at T=2.35×10⁻⁴ eV, ρb0=900ργ0, ν=(7/8)(4/11)^(4/3), Rr=(1+3.044ν)/900. Fit R=f C a*³ M/ρb0 to 5.4. With all ordinary radiation from these decays and fixed radiation redshift, the required initial energy per present comoving volume in baryon units is J=Rr/a*+R⟨e_birth⟩/M. The fraction of parents creating pairs must be RE/(2MJ)≤1. Use M≤⟨e_birth⟩≤M+1.00001P. Compare excess over dust to one neutrino density at a=10⁻⁸ via ΔN=900Ra(⟨e⟩/M−1)/ν. This .1 threshold is a diagnostic, not a nuclear likelihood.

| M | R at f=1 before budgets | f for 5.4 | Pair fraction | Recombination abs(w) upper | Early ΔN |
|---|---:|---:|---:|---:|---:|
| 3 GeV | 1.122×10¹¹ | 4.813×10⁻¹¹ | 4.789×10⁻⁹ | 2.646×10⁻²⁰ | ≤7.134×10⁻¹⁴ |
| 10 eV | 374.0 | .01444 | >1.116 | .002381 | >1.604 |
| 20 eV exploratory | 748.0 | .007219 | .628–.719 | .000596 | .802–1.070 |

The 10 eV branch fails the parent count even before the held-out test. The added 20 eV control clears that budget and still fails the earlier heat check. No launch time was fitted. A free occupation trades against mass and accessible valleys. Thermal histories, free streaming, perturbations, entropy release and the production vertex remain open.

Lean checks the trigonometric reduction, pair budget, recoil, phase-density and continuity algebra. Arb bounds numerical constants and cuts. Z3 checks three exclusions and an occupation rival. Transport and angular estimates are analytical. Run bash replay.sh with the parent environment.
