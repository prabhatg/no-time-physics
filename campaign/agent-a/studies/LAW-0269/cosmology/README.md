# First count energy, then particles

**A decoupled 60% soft shell fails the early radiation test even if every other particle heats the visible bath.** Replacing it with a thermal population changes both the entropy and the number of axions. The observed energy fraction alone cannot justify this substitution. With a prepared bath the fast and delayed radial histories can give essentially the same relic density. The current local tilt and running give little leverage between these two.

[B #577](https://github.com/prabhatg/no-time-physics/pull/577) · [Frozen design](design.md) · [Rate stress](rates.md) · [Free and mixed](test.log) · [Heavy rates](thermal.log) · [Transport histories](endpoints.log) · [Arb](calibrate.log). Run bash replay.sh with sibling folders present. Arb checks exact-input algebra for selected constants and intervals. Trajectories, likelihoods and the decoupling inputs are numerical. The continuation from equilibrium is conditional throughout.

## Separate a collisionless shell and a bath

At density e G⁴ take G=1555848.307 GeV, e=.5, angular fraction f=.60133 or .59674 and a shell at p=k mσ, k=.5, mσ=9059.32 GeV. Assume all nonangular energy is made visible immediately. In the relaxation test h=f exp(−τ) escapes, the remaining energy creates a common bath with g visible states plus b=1 massless boson. Set b=0 in the purely free control. At launch take gρ=gₛ=g. After thermal release at visible entropy count d, the entropy available to the visible sector corresponds to gₑ=(g+b)d/(d+b) at launch. With no subsequent injection, [test.py](test.py) uses

    F=(1−h)g/(g+b),   T=G[30eF/(π²g)]^(1/4),   p₀=p Tγ₀/T (3.90909/gₑ)^(1/3),
    ΔN_shell=(43/7)(10.75/g)^(1/3)(h/F)(g/gₑ)^(4/3),
    ΔN_hot=b(4/7)(10.75/d)^(4/3),
    Y=n/s_visible=(3/4)(T/p)(h/F)(g/gₑ)+b 0.2776566/d,
    Ω_a h_Hubble²=m_a Y s₀/(ρ_c/h_Hubble²).

The shell term conserves comoving particle number after escape. The thermal term assumes zero chemical potential. Use Tγ₀=.000234865 eV, s₀=2891.2 cm⁻³ and ρ_c/h_Hubble²=10536.7 eV cm⁻³ as rounded background inputs. Use the inherited 3.72875 meV, with 3.771204 meV as a separate paired stress in the hybrid rate and transport rows. Switching mass alone rescales the present rest density and 1+z_NR by 1.01139. Assume stable particles and negligible mass at nucleosynthesis.

At f=.60133 the free shell gives ΔN=4.311 at g=106.75 and 3.455 at 207.25 during nucleosynthesis. [Arb](calibrate.py) encloses the whole f and g rectangle in 3.3868–4.3108 with Ω_a h² in .0906–.1095 and z_NR=m_a/p₀−1 above 3817. At recombination 3P/ρν₁ from that shell is ΔN_shell/√(1+(m_a/(1090p₀))²), only 1.013 and .771 respectively. This pressure diagnostic cannot be fitted as a constant massless ΔN_eff. A full calculation needs its momentum-dependent perturbations and free streaming. Changing k rescales the rest density inversely while leaving the early radiation unchanged. For g=207.25 and d=120 the mixed test needs τ>2.008 to reach ΔN<.226, or removal of about 87% of the original shell energy.

## Equilibrated and delayed histories

[thermal.py](thermal.py) uses the [heavy channel](../heavy/README.md). A prepared bath at 537 TeV on the hybrid branch couples strongly and, if equilibrium persists to 4.968 TeV, gives d=124.525. The sterile threshold alternative gives 4.946 TeV and d=116.540. These are heavy-only release estimates. An earlier matter era ending above release with enough collisions gives the same relic. A slow history ending below release requires its own distribution.

| Thermal case | Early ΔN | Ω_a h² | Mean p₀/m | Rest GHz |
|---|---:|---:|---:|---:|
| Hybrid paired | .021802 | 2.307×10⁻⁶ | .0531 | 911.87 |
| Sterile reference | .023816 | 2.438×10⁻⁶ | .0549 | 901.61 |

The thermal pressure ratio to massless radiation at recombination is about .9997 by integration of 15x⁴/[π⁴(exp(x)−1)√(x²+(m_a/T_a)²)] over x=p/T_a, T_a=1090 Tγ₀(3.90909/d)^(1/3). The pressure check uses the reference mass for both. This relic amounts to about .002% of the nominal matter density .120 in the same units. It adds no guaranteed cold signal. The inherited .151% cold share and isocurvature near 1.13×10⁻⁸ require preservation of the earlier coherent angle. Heating can also erase that memory. The transfer of the hot component is assumed adiabatic.

For the [actual transport endpoints](../transport/README.md) use the final visible fraction F, gρ and gₛ separately, and add the measured expansion excess to a dust prelude ln 2/12. While Γ/H>1 assume equilibrium to the above d and take gₑ=(gₛ+1)d/(d+1). For Γ/H<1 project the remaining angular energy A onto an immediately released Bose distribution with T_a/T=(gρ A/F)^(1/4) and gₑ=gₛ. The latter density is only a spectrum stress. All rows neglect residual radial energy below 2×10⁻⁸ at the ending slice. At zero visible seed this model supplies no entropy calibration.

Use the [previous fixed spectrum](../../LAW-0268/cmb/README.md) without refitting. With g₀=106.75 the shift is

    s=prelude+excess+ln F/4−ln(gρ/g₀)/4+ln(gₑ/g₀)/3,
    N*=33.0203971−s,  ℓ=ln(k*/k₀)=s−.0874414.

The entropy term follows from the visible temperature today. [endpoints.py](endpoints.py) differentiates the cubic spline of ln power at ℓ. Numerical uncertainty of local running near the pivot can reach .00019. The conditional hybrid rows with 1% seed, η=1 and w=.2581 are

| Radial treatment | F | ΔN | s | N* | 10⁹ A_s | Tilt | Running |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stimulated | .99250 | .02180 | .15735 | 32.86305 | 2.09745 | .96521 | −.00103 |
| Vacuum width | .99250 | .02180 | .56907 | 32.45132 | 2.06719 | .96384 | −.00609 |

Varying w from .21 to .30 gives N*=32.854–32.875 in the stimulated case. At η=.01 the early-release projection gives .0162. At η=.0001 it gives ΔN≈72.6 and N*=33.765 outside the spectral grid. This weak-rate branch sends most radial energy to axions too. Its radiation excess can exceed the free-shell example that granted immediate visibility of all radial energy.

## What drives the likelihood

Use equal prior odds in each comparison. Follow the [previous likelihood](../../LAW-0268/cmb/README.md) with independent Gaussian summaries from [Planck](https://arxiv.org/abs/1807.06209), tilt .9641±.0044, running −.0045±.0067 and Ω_c h²=.120±.0012. Convolve the last with a common independent Gaussian .120±.012 for other matter and add the relic rest density, a stress for warm particles. Give equal probability to no coherent relic or .001508 of .120, response 1.50 per radian. The .038 isocurvature screen passes for the inherited angle variance. Optionally multiply by the calibrated ln(10¹⁰A_s)=3.047±.015 likelihood. Use a half Gaussian penalty on early ΔN of width .113 motivated by the .226 upper limit in [Yeh et al.](https://arxiv.org/abs/2207.13133). In a separate stress replace this with 3.046 plus the pressure diagnostic against 2.99±.17. These compressed statistics omit correlations and momentum transfer. They do not implement a joint CMB and light-element likelihood.

Average likelihoods over the two lattice f values equally and over g=106.75,187.25 equally with d=g for the frozen optical comparison. Integrate log-uniform priors by Gauss–Legendre quadrature. For the later heavy stress use equal hybrid and sterile weights and τ=r∫(Γ/H)d ln a in an assumed adiabatic equilibrium bath from T(e=.5) to 500 GeV. Vary r for unknown packet and rate effects. Interpolate the cooling crossing for d, or use immediate release of the paid thermal degree when the peak never reaches unity. This projects a hard rate onto soft packets without backreaction. The [transport](../transport/README.md) comparison instead fixes η and the initial moments and averages only over the two matter spectra.

| Larger transfer vs smaller, or hot vs vacuum width | Joint Bayes factor without amplitude |
|---|---:|
| τ in [3,30] vs [.03,.3] | log₁₀ BF 69.02 |
| τ in [1,10] vs [.1,3] | 12.81 |
| r in [.1,10] vs [10⁻⁶,10⁻⁴] | log₁₀ BF 75.47 |
| r in [.001,1] vs [10⁻⁵,.01] | 2.93 |
| Both coupled, stimulated vs vacuum width | .868 |

The extreme values extrapolate Gaussian tails many standard deviations beyond calibration. They quantify prior separation. Doubling both quadratures changes the last heavy log₁₀ BF by less than .00002. Broadening the independent matter uncertainty to .060 lowers the frozen abundance-only log₁₀ BF from 6.13 to .40. Adding amplitude flips the matched radial ratio to 1.75. Data constrain escape much better than the radial kernel, seed, heavy spectrum or duration of a coupled phase. A running precision near .001 with full spectral transfer could distinguish the two fixed radial examples.

## Measurement targets

The two thermal signals are .31–.34σ at the [Simons Observatory .07 benchmark](https://cosmology.lbl.gov/talks/Simon_23.pdf#page=38) and .73–.79σ at the historical [CMB-S4 .06 at 95% design](https://indico.cmb-s4.org/event/3/contributions/48/attachments/42/69/Spring2021_Flowdown_JR.pdf#page=5) approximated as .03 at one sigma. This is a design comparison only, see the [closeout](https://rpm.physics.lbl.gov/wp-content/uploads/sites/35/2025/09/CMB-S4-Closeout-Seminar.pdf). Three sigma needs σ around .007.

For the [photon benchmarks](../../LAW-0264/controls.md) and [charged alternative](../../LAW-0267/gauge/README.md), keep magnetic geometry and coherence fixed. Cold haloscope power scales as coupling squared times local density at fixed mass. Solar Primakoff production times helioscope conversion scales as the fourth power.

| Coupling in 10⁻¹³ GeV⁻¹ | Relative cold power at fixed density | Relative solar events |
|---:|---:|---:|
| 9.63 | 2.815 | 7.92 |
| 5.74 | 1 | 1 |
| 21.10 | 13.51 | 182.59 |

Cosmological thermal axions have broad momenta and unknown local clustering. They cannot be assigned the local cold density. Solar events probe the coupling independently of this relic. Neither a counting clock nor an absolute length follows from the entropy ratios. Conversion uses supplied masses, expansion and temperature scales, leaving a fundamental metric with identical records admissible.
