# An excess can survive a damped response

**The first moving shell has about eight times its instantaneous stationary occupation. Its fitted amplitude damps faster than the stimulated kinetic model would suggest.** These observations can coexist. A frequency spread alone can damp the observed response without changing any oscillator's occupation. The measured short pulse cannot identify a chemical lifetime or infer a suppressed vertex.

[Design](design.md) · [Shell projection](shell.py) · [Fluxes](shell.log) · [Fits](window.py) · [Results](window.log) · [Underlying response](../response/stats.log). Run bash replay.sh with sibling response and inverse/inputs. All diagnostics are numerical except the analytic identities. The [B review](https://github.com/prabhatg/no-time-physics/pull/581) and response summaries were known. The moving first-shell response was added to test the mismatch of mode selections.

## Which occupancy?

For a shell with d modes and energy share A in physical volume V use n=ρVA/(d E). Use the assigned angular and radial columns as given, omitting the angular zero line and making no transfer to the radial rest mode. Set m=1, ρ=.5(G/m)⁴, and mL≈32. At 4800 the interval .45<k<.55 contains 24 modes at k=.479927 with n=2.269×10⁹, giving Γ₀(1+2n)=.00162 and a fixed-daughter relaxation time of about 617/m. Γ₀/m=3.57325×10⁻¹³. The ±.10 band gives 2.079×10⁹. These are mapped classical occupations, not measurements of on-shell quanta.

The six k=.196209 modes average 9.129×10⁹, reproducing B's estimate. The isolated zero mode gives 3.181×10⁹. The average over all seven modes below .2 is 8.279×10⁹. At 640 and 1600 the first moving shell has 8.721 and 8.848 billion, respectively. Its angular surroundings change dramatically while it stays populated. The excess ratio has **not** been eight throughout this interval. A changed balance point can produce an excess even when the count is nearly stationary.

## The relaxation test

Use the same [inverse kernel](../inverse/README.md) at fixed daughter occupations. At parent (E,k) let x be uniform on [(E−k)/2,(E+k)/2], with u=n(x), v=n(E−x). Then

    dR/d(mt) = −B [C R − I],    C=⟨1+u+v⟩,    I=⟨uv⟩,
    B=(Γ₀/m)(E²−k²)²/E,    R*=I/C,    Γrelax/m=B C.

Here R is occupation per radial mode. The vertex factor is the square of the invariant mass squared for a derivative coupling on two massless lines. We use the free energy or insert the fitted response energy as a sensitivity test, leaving the occupations fixed. The latter assumes free angular dispersion, unit external normalization and no medium vertex correction. Piecewise-linear interpolation and exact quadratic averaging give the following continuum projection at the first moving momentum, using the free energy for a common comparison.

| mt | R/R* | Γrelax/m |
|---|---:|---:|
| 640 | .990 | .01750 |
| 1600 | 2.910 | .00539 |
| 4800 | 8.089 | .00159 |

At 4800, inserting the fitted moving frequency 1.00229 gives 7.979 and .001540 (650/m). At k=0 the fit gives 2.745 and .001574. The two rates do not measure the net loss of the entire radial population. Even in this kinetic model the fractional loss of the selected mode is Γrelax(1−R*/R). In a stationary, linear, weakly damped oscillator model without pure dephasing, amplitude damping is half the population relaxation rate. The observed 2γ/Γrelax is 3.48 for the first moving mode and 3.93 at rest. Collisions with other modes, coherent transfer and nonstationarity all break this simple identification.

## Finite box and bandwidth

Replace the infinite-volume decay surface average by a sum over momenta q and k−q with lattice magnitudes x,y. Exclude zero daughter momenta and use the measured shell means to assign occupations to individual lattice directions. The normalization follows by integrating the polar angle in the continuum

    ∫ d³q δ(E−x−y) F/(4π x y) = ⟨F⟩/2,
    ⟨F⟩ → 4π²/V Σ δ_T(E−x−y) F/(x y).

The first line holds for axisymmetric F, massless continuum dispersion and E>k. For F=C's or I's integrand use a rectangular-pulse kernel T sinc²(TΔ/2)/(2π), sinc(z)=sin(z)/z, or a unit-area Gaussian with the same peak curvature relative to peak height, T exp[−(TΔ)²/12]/√(12π). The on-shell vertex is held fixed. Finite width here diagnoses the adequacy of the continuum assumption. It does not authorize energy mismatch in a collision equation. We stress |Δ|<.2 and .1 and the uncut pulse as a leakage control.

At the fitted moving energy, the nearest two-mode detuning .01053 exceeds Γrelax/m by nearly seven times. T=64 and cut .2 give .001171 rectangular and .001288 Gaussian. At T=550 they give .000103 and .000329. The uncut rectangular kernel at T=64 even reverses the inferred excess, because its tails sample the highly populated far-detuned infrared pairs. The Gaussian stays near the cut result. A continuum delta function is unsafe in this small box. These calculations impose isotropic occupations and ignore relative phases. The coherent triad in [the inverse audit](../inverse/README.md) reverses flow by changing phase alone.

## Can the response distinguish these explanations?

Use Z exp(−γt) sin(ωt+φ)/ω on the impulse projection. The original fit has zero phase on [0,32]. The ranges below span seven fit intervals, with phase free or fixed. A free phase relaxes the exact initial condition and serves only as a systematic check.

| Late mode | ω | Z | γ | Range of γ | Original held-out relative RMS |
|---|---:|---:|---:|---:|---:|
| Rest | .98300 | .98462 | .003092 | .00277–.00390 | .1135 |
| First moving | 1.00229 | .98444 | .002680 | .00225–.00307 | .0970 |
| Third axial | 1.14933 | .99639 | .007226 | .00360–.00723 | .1173 |

Only the first moving mode passes the 10% prediction test at this age. The original amplitude fit coefficient is not an independent spectral residue measurement. The vacuum envelope gives |γ|<10⁻⁹. At 640 the k=0 estimates change from .01017 to .01343 with refinement, .01017 to .01141 with seed and .01104 on the larger mixed volume/spacing case. All choices together span .00808–.01362. The late window envelope does not include this missing late replication uncertainty. No late spacing or seed error bar can be transferred from these early fits.

For the finite-band diagnostic, Hann-window the response in [0,64], zero pad, and measure the fraction of positive-frequency Fourier power outside ω±2π/64. The first moving mode gives 8.317% versus 8.210% for a synthetic pure fit with the same window. Vacuum already gives 8.207%. The difference is a shape test. Power leakage does not measure the continuum spectral weight.

For any γ>0 an exact positive rival for the normalized fitted shape uses undamped frequencies ν>0 with weight

    W(ν)=4γν² / {π[(ν−ω)²+γ²][(ν+ω)²+γ²]}.
    ∫ W(ν) sin(νt)/ν dν = exp(−γt) sin(ωt)/ω, t≥0.

Indeed W/ν is the difference of two shifted Cauchy densities divided by ω. Their full-line Fourier transforms give the identity by odd reflection. The initial slope fixes ∫W=1. Integration checks the normalization and six times to 10⁻⁸. With the original fitted ω and γ and **unit** normalization this rival has 7.81% full-record relative RMS at the first moving mode. It is an observational rival for a single projection, not a solution of the entire interacting action. A fitted response alone does not resolve a population lifetime, its suppression, or a unique partition into a pole and a continuum.
