# Can the radiation spectrum be forgotten?

**Independent physical audit.** In a classical resonance model even the initial **number, pressure and energy together** miss a 3% shift in the final excess radiation. The test uses the [earlier widths and collision normalization](../../LAW-0258/radiation.md) and the same [central pressure table](../eos/eos.py). The momentum evolution is independent. No scalar phase data enter this radiation stress test.

[First protocol](plan.md) · [Additional protocol](counts.md) · [Collision solver](bins.py) · [Results](bins.log) · [Tail checks](tail.py) · [Lean](Shell.lean)

## Why a large total rate can miss a band of momenta

Take a massless isotropic angular component, visible equilibrium, a scalar mediator of mass m = 10.7819495619 GeV, angular width Γ = m³/(32πv²) and angular branch B = 2/3 at v = 1180484.28888 GeV. Start a = 1 with visible temperature 1 GeV. Write x = ap, y = aq in GeV and use the comoving angular energy

    U = C ∫ x³ f(x) dx/(2π²),    C = π⁴/90.

The constant makes an exponential f give one boson's energy at the reference temperature. This interpolates between Bose thermodynamics and classical kinetics as in the earlier approximation. It is a model choice. A true Bose kernel needs stimulated factors and a different equilibrium shape. For a comparison using momentum evolution in different microscopic models see [D'Eramo, Hajkarim and Lenoci](https://arxiv.org/abs/2311.04974) and [the QCD axion calculation](https://arxiv.org/abs/2410.18186).

The on-shell delta function fixes the incident angle by 2xy(1−cos θ) = a²m². Integrating over cos θ cancels the xy from the two invariant phase-space measures, giving uniform dx dy on xy ≥ (am/2)². At fixed comoving sum S = x+y denote by R(S) the mean of f(x) f(S−x) over that allowed interval. A spin-zero state returns angular energy isotropically in its rest frame, hence uniformly in daughter x at fixed S by a Lorentz boost. Eliminate it promptly and write a prime for d/d ln a.

    f′(x) = 2mΓa/(C H x²) ∫allowed dy [(1−B)exp(−S/(aT)) + B R(S) − f(x) f(y)].
    (a⁴ b)′ = a⁴(b−3P) − U′,    3M²H² = b + U/a⁴.

Here b is visible energy density. The return term redistributes energy, since the mean of x is S/2 for any symmetric split. It cannot by itself change U. For exponentials at temperatures T and t, the integrated source recovers mΓ(1−B)[n(T)−n(t)] per proper time and physical volume. Indeed ∫allowed dp dq (p+q) exp(−(p+q)/T) = m² T K₂(m/T) = 2π² n(T), from the integral representation of the modified Bessel function. At equal temperatures the kernel vanishes pointwise.

**A conditional continuum bound.** For x ≤ .5, the partner needs y ≥ m²a²/(4x) > 58. Thus on a bounded grid there is no resonant loss there. To challenge this cutoff assume H a² ≥ H₀ = 10⁻¹⁸ GeV and f(y) ≤ exp(−y/L) for y ≥ 58 throughout evolution, in GeV units. The latter is an extra premise about an unobserved tail. All gains are nonnegative. Integrate the loss coefficient alone over d ln a from 1 to infinity. For L = 2 or 3 the maximal integrand is at x = .5 by differentiating x⁻² exp(−m²a²/(4xL)). With z = m²/(2L), use a² ≤ exp(2(a−1)) and a² ≥ 1+2(a−1) to give

    optical depth ≤ 8mΓL/(C H₀) ∫₁^∞ a² exp(−za²) da
                  ≤ 8mΓL exp(−z) / [C H₀ (2z−2)].

[Arb](tail.log) encloses the last expression below 6.071×10⁻⁶ at L = 2, giving survival above .9999939. L = 3 weakens the floor to .7992. These are lower bounds for the homogeneous loss factor. A hard unbounded tail, nonresonant processes or large occupation can defeat the argument. Lean proves finite shell identities and kinematic implications. Z3 checks three exclusions and four witnesses, including the monoenergetic number constraint and a three-bin escape. No formal proof of the kinetic equation or its integration is claimed.

## Matched preparations

Hold U₀ = π²/30 GeV⁴ and pressure U₀/3 fixed. The controls replace 25% of the energy of the normalized exponential by a constant f in the indicated bins. After seeing the first two attacks, the count test also matches ∫x² f dx by splitting that energy between two bands. The coefficient follows from a linear equation, without a fit to final radiation.

| Initial replacement | Peak f | Final U/U₀ | ΔN_eff at 10 MeV |
|---|---:|---:|---:|
| None | .94 | 1.1030 | .055413 |
| x < .5 | ~100 | 1.3090 | .065969 |
| 4.5 < x < 5.5 | .70 | 1.0633 | .053386 |
| 1 < x < 2 plus 4.5 < x < 5.5, matched count | .70 | 1.1353 | .057066 |

Momentum bins have spacing .125 GeV up to 20 GeV. Use symmetric linear smoothing of the threshold over one cell normal to xy = (am/2)², and the same weights in R. Stop once the entire grid lies below threshold, then conserve visible entropy to .01 GeV with free angular redshift. Quote (4/7)(U/U₀)/(.01a_final)⁴ before neutrino decoupling. Use implicit Euler with Newton iterations, ramping to Δ ln a = .01. Doubling the step, doubling the bin width or increasing the cutoff to 24 on the coarser time step gives maximum spread .000138 from the table. The initial continuum kernel normalization differs by .20% on the finer grid and .82% on the coarser one. The discrete total energy minus accumulated trace work drifts by less than 2×10⁻¹⁴ in initial energy units. This cancellation shares the quadrature and cannot establish continuum accuracy.

All shifts clear the 1% and mesh gates in the model. Large occupation invalidates the soft test as a dilute forecast. Even f below one leaves quantum corrections uncontrolled at percent precision. A full calculation needs spectral reheating data, Bose factors, plasma dispersion, mediator storage, off-shell scattering and a thermal history that reaches the specified preparations. The old .062823 started at 10 GeV with an enforced shape. These results do not establish a correction to that number in a common cosmology.

The matched-count shift .00165 needs roughly 67 times smaller uncertainty for one standard deviation compared with σ = .11 in the [ACT DR6 extended-model comparison](https://arxiv.org/abs/2503.14454) assuming freely streaming radiation and standard light-element physics. The experiment would infer energy from the CMB and light elements. It would not reconstruct the initial distribution uniquely. A direct additional record would be the relative population in 1–2 GeV at preparation. Phase-space volume and momentum use calibrated geometry, and the rate uses proper time. Counts do not exclude a fundamental metric. No new likelihood, dark matter yield or reheating closure follows.
