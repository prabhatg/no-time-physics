# Can a coherent angle make the cold relic?

**At one radian the single-sector cosine gives 0.058% of dark matter.** Agent B's estimate survives an independent integration. For the entire cold density this model would need an angle closer to the unstable maximum than the inherited phase fluctuations permit. This result tests a specific preparation. It does not exclude strings, late kicks, a different angular potential, altered thermal history or regeneration after fragmentation.

[Plan](plan.md) · [Pendulum integration](cold.py) · [Results](cold.log) · [Additional shape test](flat.md) · [Flat example](flat.log) · [Algebra](Angle.lean) · [Interval and solver checks](gates.log)

## A single phase after reheating

Use f²=M m_p, M=2.435×10¹⁸ GeV, m_p=.938272 GeV and m₀=(.0755 GeV)²/f. Take a radiation universe, g=g_s=75, entropy conserved, H=hT², h=π√(g/90)/M, m=m₀(.15 GeV/T)ⁿ for T>.15 GeV. The [lattice study](https://arxiv.org/abs/1606.07494) discusses χ falling with a high-temperature exponent near eight. Here n=4 approximates the mass exponent. Normalization, the sudden crossover, constant g, no damping, no extra matter and the cosine shape are explicit simplifications. The exponent stresses are scenarios. They have no likelihood weights.

The coherent phase θ in radians has kinetic coefficient f² and potential m²f²U with U=1−cos θ. The new coordinate x=m/((n+2)H) has proper-time derivative m. The regular no-kick solution obeys

    θ″ + a θ′/x + sin θ = 0,    a=(n+3)/(n+2).
    E = θ′²/2+U,    E′ = −a θ′²/x.

Primes are x derivatives. At small amplitude the action per cycle divided by 2π tends to E in dimensionless units. At finite amplitude it is J=8[EllipticE(k)−(1−k)EllipticK(k)]/π with parameter k=E/2. The predicted number to entropy ratio is mf²J/s once adiabatic. For x=1 at T₁ this gives the cold fraction

    F = C xᵃ J,    C=m₀ f²(n+2)hT₁² / (s(T₁) × .44 eV).

The .44 eV benchmark approximates [Planck's Ω_c h²=.120](https://arxiv.org/abs/1807.06209) at standard present entropy. It only enters the final comparison. Changes of g and m later on preserve this yield under adiabatic evolution. For θ near π integrate log(π−θ) until departure by one radian. DOP853 starts at x=10⁻⁵ and averages xᵃJ over x=640–800. All endpoints precede the crossover. Doubling the terminal x changes the inferred F at the fitted full-density angles by less than .001%. This is a convergence check. Uncertainty in the plasma and phase transfer is much larger.

| n | T₁ in GeV | F at 1 rad | F at π−2.15×10⁻⁶ | log₁₀(π−θ) for F=1 | T at one-radian departure in GeV |
|---|---:|---:|---:|---:|---:|
| 3.5 | 3.341 | .000403 | .0667 | −59.75 | 1.358 |
| 4 | 2.543 | .000575 | .0917 | −46.70 | 1.159 |
| 4.5 | 2.020 | .000781 | .1207 | −37.53 | 1.011 |

The small-angle Bessel solution has index ν=(a−1)/2 and F/θ²→C 4^ν Γ(1+ν)²/π. At n=4 Arb gives .000542785. The .001-radian numerical ratio agrees to 3×10⁻⁷ relative. The zero control remains zero. θ is a freely prepared displacement here. Exact alignment in the original inflation model does not supply it.

## An analytical delay obstruction

Write d=π−θ. Until d=1, (xᵃd′)′=xᵃ sin d≥(5/6)xᵃ d. Starting at rest, d increases. Iterating the positive integral kernel twice per term yields d(x)≥d(0) Σ cⱼ x²ʲ for any finite truncation, with c₀=1 and

    6(2j)(2j−1+a)cⱼ = 5cⱼ₋₁.

Using the largest a over n in [3.5,4.5] minimizes each term. With 100 terms beyond the constant, Arb at 160 and 256 bits gives necessary d(0)<1.604×10⁻⁷ to remain within one radian through x=20, and <8.018×10⁻³⁹ through x=100. Conversely d″≤d gives d≤d(0)cosh x there by positivity of the Green function for d″−d. Thus 10⁻⁴⁵ suffices through 100. These bounds concern departure, independent of the numerical conversion to a relic. Lean checks recurrence algebra, damping, shape and threshold implications. Comparison, the Bessel and action formulas are analytical. Z3 checks explicit inequalities and witnesses in [gates.py](gates.py).

## What can defeat this?

The inherited uncorrelated phase amplitude σ=2.15×10⁻⁶ per logarithmic pivot interval would overwhelm the fitted displacement. For a homogeneous patch where linear response applies, entropy power in the total cold component is (w σ dF/dθ)² at fixed observed total density, with w the transferred rms fraction. Take A_s=2.10×10⁻⁹ and use .031 only as the [earlier design screen](../../LAW-0258/pivot/README.md), since [ACT Table 6](https://arxiv.org/abs/2503.14454) distinguishes spectral templates. At w=1 the slope must stay below 3.81233 per radian. The local crossing at n=4 occurs at detuning .0018125 with F=.04234, over 800 noise widths away. The formal linear diagnostic in the last row of the angle scan is inapplicable at detuning σ. See [anharmonic axion isocurvature](https://arxiv.org/abs/1304.0922). No isocurvature likelihood for a fragmented state follows.

An [exploratory rival](flat.py) takes V=U−U³/12. The cold curvature and quartic term are identical. The sixth derivative changes, and 4/3−V=(2−U)²(4+U)/12 makes the maximum flat. The same equation with V′ and the action evaluated by quadrature gives F=1 at detuning .02096. This costs an angular coefficient fixed to flatten the maximum. The linear response is 57.02 per radian. It fails with conserved perturbations and passes with w=.01, requiring w<.0669. That suppression is a second input. Neither alteration is derived. A temperature-dependent sixth cumulant or a direct calculation of angular perturbation transport could challenge the rival. Equal χ alone does not fix the dark fraction.

Reproduce with `bash replay.sh` or `bash replay.sh --skip-lean` using the parent environment. This independent model audit shares the inherited pivot noise and cold parameters. Phase, density fractions and isocurvature are dimensionless. Durations enter via metric expansion, lengths via physical volumes and calibrated pivot wavelength. Neither absolute scale follows from counts. A fundamental metric with identical records remains allowed.
