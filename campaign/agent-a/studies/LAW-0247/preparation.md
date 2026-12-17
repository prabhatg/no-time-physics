# Does a smooth inflation exit restore the crossover fit?

[Review #532](https://github.com/prabhatg/no-time-physics/pull/532) · [Additional design](late.md) · [Tanh model](tanh.py) · [Scores](tanh.log) · [Mass scan](fit.py) · [Likelihood diagnostics](fit.log) · [Independent Gaussian exit](exit/README.md) · [Inflation and perturbations](inflation/README.md)

## B's test and what changes with a bath

**Numerical replay.** The two scripts and outputs under B are from [Agent B's review commit](https://github.com/prabhatg/no-time-physics/tree/884448434/campaign/agent-b/drafts/review-2026-12-14/pr531). Both [abrupt versus smooth](B/dust.log) and [width and trace](B/trace.log) reproduce to the printed precision. At hᵢ=H_inf/m=.1, Γ/H_inf=.3 and switch width W=2 the reported residual is 3.81×10⁻¹² in B's radiation normalization, versus 7.54×10⁻⁶ at W=.5. At hᵢ=.15 these are 5.52×10⁻⁹ and 1.70×10⁻⁴. An imposed plasma source .001b changes the smallest estimate to 1.14×10⁻¹⁰. That perturbation leaves radiation dilution at 4Hb in the B script. It treats the trace as a test force. A varying source also contributes to the particular velocity. The quoted amplitude at a finite endpoint need not be a purely free amplitude.

**Analytical limit.** For an undamped oscillator whose minimum follows a tanh of scale τ, the exact amplitude gain is z/sinh z, z=πmτ/2. It behaves as 2z exp(−z). The logarithmic rate is π/2. The growing prefactor precludes a uniform constant times exp(−πmτ/2). A bound with any smaller positive rate exists. [Lean checks the envelope](linear/switch.md) and the radiation Bessel reduction. The Fourier transform is analytic work, numerical evaluations use Arb. A smooth compact transition need not have an exponential bound. A tanh *hazard* also does not make the total gravitational source a tanh.

## Coupled exit and thermodynamics

**Model.** Use x=mt_J here. Let L,d,b be remaining vacuum, dust and bath densities in units of C₀=3M²m². The release is local in supplied proper time, with no jump in the scalar or velocity. Keep B's hazard and evolve

    c=.5 hᵢ [1+tanh((hᵢ x−8)/W)],    γ=Γ/m,
    L′=−cL,    d′=cL−(3h+γ)d,    b′=γd−h(4b−F_b),
    Y′=V,      V′=4L+d+F_b−Y−3hV,
    (1+Y)h²+hV=L+d+b+Y²/4.

Initially L=hᵢ² and d=0, with the cold bath vacuum offset b₀ described below. Use Y=4(L+b₀), V=0. The initial h differs from hᵢ by this small offset. At finite start c is exponentially small for a sufficiently early launch. Doubling the center to 16 tests this. The rates, thermalization and time profile are imposed. No scalar coordinate is reset. [Lean](Bridge.lean) verifies the summed conservation equation and T(s a³)′=C₀ a³γd for an equilibrated bath with zero chemical potentials. Comoving entropy increases at reheating. The ideal isolated crossover conserves it even with rapidly varying heat capacity.

**Temperature input.** On both heating and cooling use the [matched central pressure](pressure.md) at 512 knots per log temperature above 170 GeV and the low-temperature susceptibility reconstruction from 140 to 170. Invert the monotone density table to obtain F_b(b). Below 140 continue the trace by its barotropic tangent F_b=4b₀+a(b−b₀) with a=dF_b/db at 140. Then T∝(b−b₀)^((1−a)/(4−a)). This made-up continuation includes an offset vacuum. It tests survival of the signal after decay and is **not** a prediction through the later QCD transition or nucleosynthesis.

Project at x=1150 and 1450 with q=Y−F_b, V₀=−ah(4b−F_b) and k²=4(ρcold/s)target s/C₀. The score C=[q²+(V−V₀)²/Φ]/(√Φ k²) uses the inherited target ρcold/s≈.43746 eV. The leading derivative removes the moving minimum once residual injection has died away. This projection is approximate. Scores at 170 GeV relative to the pure bath convention can be huge from tracking remaining vacuum and dust. Calling that entire offset a free wave would be wrong.

## What survives

**Numerical, fixed m=5.43157422 meV and W=2.** The source column is (L+d)/b at the cooling crossing of 170 GeV. The entropy ratio is final comoving bath entropy divided by its value at this crossing.

| hᵢ | Γ/H_inf | Peak GeV | Source | Entropy ratio | C | Refit mass in meV | Range μm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .10 | .3 | 208.5 | .713 | 1.640 | .312 | No grid crossing | — |
| .15 | .3 | 254.8 | .167 | 1.142 | .629 | 4.870 | 40.52 |
| .10 | 1 | 260.5 | .0631 | 1.055 | .853 | 5.133 | 38.44 |
| .15 | 1 | 318.3 | .00537 | 1.004 | .718 | 5.175 | 38.13 |
| .10 | 4 | 306.3 | .0237 | 1.023 | .808 | 4.947 | 39.89 |
| .15 | 4 | 374.3 | .00167 | 1.001 | .739 | 5.235 | 37.70 |

For hᵢ=.1, Γ/H_inf=.3 at the reference mass, H_inf=.543 meV and Γ=.163 meV. The radiation-only convention Γ=H_GR(T_R) at g*=106.75 gives T_R≈341 GeV. The lower actual maximum reflects the slow conversion. Thermal baryogenesis must occur within the achieved temperatures and survive entropy production. A temperature above the crossover alone gives no CP violation.

No case in the 72-point primary table passes a ±10% energy test. This is not a continuum exclusion. At hᵢ=.1, Γ/H_inf=.3 the first row changes from .312253 to .312248 on refining the hot grid from 512 to 2048, and to .3033 on widening the matching interval. At Γ/H_inf=4 the same widening changes .808 to 1.066. For each refit we varied m holding hᵢ, W and Γ/H_inf fixed, which changes the dimensional inflation and decay scales. Search 3–7 meV by .05, refine sign changes by .0025 and test the interpolated solution. The no-crossing row peaks at .381 on that grid. These are candidate fits, not unique solutions.

**Independent exit challenge.** The [Gaussian conversion](exit/README.md) with γ=.4 and hᵢ=.1 gives C=1.061 for rms width 10 in mt under a high-temperature tangent. Keeping the tabulated pressure instead gives about .805. One of 99 refined thermal grid cases passes the abundance cut and none also passes both the low-incoming and negligible-source cuts. The nominal tangent case responds to a one-part-per-million delayed pulse. This is why the exit model cannot yet be called generic.

**Kination.** [New pressure-dependent tests](kinetic.log) use the same cold phase and instantaneous conversion as the [previous pulse study](../LAW-0246/stiff/README.md). The required kinetic era ranges from .0001255 to .001526 e-folds in the tested positive examples. At the central pressure ±.1% in width gives C=9.22 or 10.27. At s=1,q=.3 the same fractional changes give 1.033 and 1.152. The duration, displacement and phase are fitted together. No universal 0.1% tuning probability follows. Two freely redshifting components would need R/K=exp(−2L)≈.99756 at entry for L=.00122. This contradicts an initially pure kinetic era. The [published comparisons](../LAW-0246/stiff/README.md) have much longer durations. No established model selecting this brief impulse was found.

## What is measured and what is inferred

* **Density likelihood, conditional.** Use a Gaussian compression of [Planck base ΛCDM](https://arxiv.org/abs/1807.06209), Ω_c h₀²=.1200±.0012. At fixed m, γ/hᵢ=.3 and a fixed thermal prescription take ln L/Lmax=−(C−1)²/(2×.01²), with Lmax at exact agreement. On a follow-up 21×51 grid (hᵢ=.10 to .20, W=.5 to 3), four points lie within 1% and 30 within 10%. Best hᵢ=.185, W=1.95, C=1.00274. Changing the join gives 1.177. This is an exploratory conditional likelihood, not a posterior, grid probability or refit of CMB peaks. More than one parameter cannot be identified by one density.
* **Mass information.** Starting directly at the isolated 170 GeV adiabatic solution recovers 5.43157422 meV and range 36.3296 μm, with ∂ln C/∂m≈−.84494 per meV. At fixed nuisance parameters a 1% log-density error gives Fisher information ≈7139 meV⁻² and local σ≈.01184 meV. Free variation of an exit parameter with nonzero slope makes the one-datum profiled information zero. The [Gaussian-exit information](exit/README.md) gives an independent example for T_R.
* **Prior dependence.** For the central hot rest atom, exact zero incoming and A≤.1 both have probability zero. For an atom at the exact inverse they both have probability one. Under the [earlier uniform Y,h prior](../LAW-0246/statistics.md), exact zero has probability zero, while A≤.1 has numerical probability 3.015×10⁻¹⁰ and 2.223×10⁻¹¹ at the lighter and heavier mass. These statements use the same central hot curve and boundary convention. A smooth deterministic exit defines no ensemble on the initial data. The four grid hits above are not a prior.
* **Prediction test.** One independent pole measurement can fix the single mass while holding out the abundance, provided the history has also been specified independently. Equivalently a density fit predicts a force range and rest frequency. Measuring both tests the mapping 2πνλ/c=1 but adds only one mass direction. The portal frequency and κλ probe different parameters. No fixed number of these measurements validates a free function of temperature or time.
