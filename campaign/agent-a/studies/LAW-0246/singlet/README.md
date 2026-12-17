# The same transition sets a force range and a gravitational wave frequency

**Conditional failure.** Replace the smooth electroweak source by a first-order vacuum release, starting in equilibrium. The coherent scalar alone fits the cold density at **1.60 meV and 123 μm**, compared with the inherited 5.43 meV and 36.33 μm. Including expansion gives 1.61 meV and 122 μm. For an attractive unscreened Yukawa strength of 1/3 both new fits fall well inside the excluded region of [Lee et al., Fig. 5](https://arxiv.org/pdf/2002.11761#page=4). The [LAW-0244 table](../../LAW-0244/limits/README.md) puts the two short-range crossings near 54 and 57 μm. Its numerical transcription stops at 100 μm, so the longer-range comparison uses the plot directly. This failure applies to one proposed preparation and source.

## Inputs and model

[Caprini et al., §4.2.2, Eq. 30 and Table 3 A](https://arxiv.org/pdf/1512.06239#page=29) add a real Z₂-odd singlet with zero late vacuum expectation value. Its portal is a₂ H†H S²/2 with a₂=2.8, b₄=2.1 and mS=250 GeV. Their one-loop example gives T*=70.6 GeV, α=.09, B=β/H*=47.35 and φ*/T*=3.39. The example supercools far below 160 GeV. We replace the earlier crossover pulse entirely. No finite-temperature potential was recomputed. A second, light gravitational scalar still couples universally to stress. The table supplies neither the full source history nor its Fourier phase.

**Assumed closure.** Use Eq. 4's vacuum energy convention and a bag equation of state with g=106.75, ρ*=π²gT*⁴/30 and E=αρ*. In the homogeneous average, vacuum V=E p and radiation R have total pressure R/3−V. Convert lost vacuum energy to a relativistic fluid, giving trace Θ=4V. Treat wall stress as effectively traceless and its energy as eventually thermalized. Set H*²=(1+α)ρ*/(3M²), M=2.435×10²⁷ eV. Instantaneous thermalization would give s+=4ρ*(1+α)^(3/4)/(3T*). Keep this dilution in the short-transition estimate. Temperature dependence of the trace within either phase, reheating feedback on nucleation, other smooth trace sources and any incoming scalar are absent. For a general potential the pressure and its temperature derivative are needed. A latent heat alone cannot fix ΔΘ.

**Analytical, conditional.** In proper time let x=βt. Independent nucleation with rate proportional to exp(x), constant wall speed and negligible expansion gives false volume fraction p=exp(−exp(x)). Indeed the extended bubble volume integrates exp(βt′)(t−t′)³ over t′<t, proportional to exp(βt), and a time shift absorbs the coefficient. For Y=Φ−1 the linear equation is

    Ÿ + 3H Ẏ + m²Y = Θ/(3M²).

In the short-transition limit each infinitesimal downward step leaves a positive displacement −dΘ/(3M²m²) relative to the new minimum. Sum the rotating displacements. Substitution u=exp(x) in ∫(−p′)exp(i m x/β)dx gives Γ(1+i m/β). By reflection and recurrence, power P=πr/sinh(πr) at r=m/β. Multiplying the displacement squared by 3M²m²/4 gives

    ρcold/s+ = (4E)² P / (12 M² m² s+).

The target is 0.437464296 eV using [LAW-0245](../../LAW-0245/heat.py) and Ωc h²=.1200. Use ℏc=197.32698046 meV μm. At fixed β>0 the yield decreases strictly as 1/[m sinh(πm/β)], giving a unique positive fit. This is a zero-spatial-mode calculation. Bubble-scale modes, velocities, gradient energy and their cooling history would be required for a total abundance.

## Tests of the fit

**Certified (Arb)** at 192 bits for the decimal inputs. Yield ratios at 1.60132 and 1.60133 meV straddle one, with lower endpoint ratio >1.0000039 and upper <.999907. Hence 123.2269–123.2278 μm by monotonicity. These are rounding bounds for a specified formula. **Numerical** direct complex quadrature gives power 1.42204×10⁻⁵ at the fit, meeting 10⁻⁶ relative tolerance. At the old mass the same ideal formula gives only 2.37×10⁻¹⁶ of the target. Such a tiny Fourier tail can be dominated by any omitted pulse.

**Numerical** results from [pulse.log](pulse.log). Each variation holds all other benchmark inputs fixed and recomputes H* and dilution. No statistical weights are assigned.

| Conversion prescription | meV | μm |
|---|---:|---:|
| Exponential nucleation | 1.6013 | 123.23 |
| Logistic p=1/(1+exp x), power P² | 0.9863 | 200.06 |
| Sudden limit, unit power | 424.64 | 0.465 |
| Half / double α | 1.436 / 1.800 | 137.43 / 109.61 |
| Half / double B | 0.872 / 2.918 | 226.21 / 67.63 |
| Expanding bag | 1.6117 | 122.44 |

**Expansion audit.** Integrate Ṙ+4HR=−V̇, H²=(R+V)/(3M²), with the damped scalar, using the prescribed p. Normalize to R=ρ* at x=0 on the unreleased radiation-plus-vacuum history. Initialize there by analytic backward continuation to x=−17, Y=4E/(3M²m²), Ẏ=0. At x=5 use thermal entropy proportional to R^(3/4) and amplitude squared Y²+[(Ẏ+3HY/2)/m]². This leading adiabatic projection drops terms of relative order H²/m². At the local fit m/H*=219 and initial Y≈6.9×10⁻⁶. The scalar is a test field. Its induced gravitational corrections, inhomogeneous fluid motion and nonlinear feedback remain open. Tightening integration tolerance 100-fold and extending to [−19,7] changes the projected fraction by <10⁻⁵. This checks the vicinity of the root only.

## A correlated measurement

**Numerical, synthetic.** [gw.py](gw.py) uses [Caprini et al., Eqs. 7–15, 20 and 23–26](https://arxiv.org/pdf/1512.06239), wall speed approaching c, adiabatic redshift with T* as quoted and no turbulence. As in the templates, neglect the few percent shift from T* to the reheated temperature in the redshift. Contrast their runaway scenario with terminal motion. Use the SM estimate α∞=.05631 for runaway, ignoring any extra singlet friction. The wall energy fraction is (α−α∞)/(1+α), zero for terminal motion. Fluid fractions K are .00361 and .00880. For finite duration take Hτ=(8π)^(1/3)/(B√(.75K)) and scale sound power by [1−1/√(1+2Hτ)](https://arxiv.org/abs/2007.08537). Both fits extrapolate toward relativistic walls. The envelope tail and lifetime are modeling uncertainties.

| Wall | Envelope peak Hz, h²Ω | Sound peak Hz | Total h²Ω at sound frequency | Four-year proxy | Factor to 10 |
|---|---|---:|---:|---:|---:|
| Runaway | .000128, 5.39×10⁻¹³ | .000642 | 4.71×10⁻¹³ | 5.28 | 1.89 |
| Terminal | absent | .000642 | 1.57×10⁻¹² | 11.62 | 0.86 |

[Robson et al., Eqs. 10–14 and Table 1](https://arxiv.org/pdf/1803.01944) give two-channel LISA design noise including Galactic confusion. Convert to h²Ωnoise=2π²f³(Sn+Sc)/(3H100²), 6.53×10⁻¹¹ at the sound frequency. The proxy is √[4 yr ∫(Ω/Ωnoise)²df] over .1–100 mHz. Doubling intervals changes it by <.1%. Dropping lifetime suppression gives 8.01 and 31.38. The threshold of ten is illustrative. This design comparison lacks a stochastic channel likelihood, instrument-noise inference and foreground marginalization. There is no LISA observation here.

**Exploratory after scoring.** At fixed T*, α and wall speed, raising B increases coherent power at any mass and raises the sound frequency. Reaching 57 or 54 μm requires B≈116 or 123 and f≈1.57 or 1.67 mHz. Restoring 36.33 μm requires B≈196 and f≈2.66 mHz. Distinguishing a sound peak near 0.64 mHz from these alternatives would test the common duration assumption if T*, α and wall dynamics were independently fixed. B is varied phenomenologically, with no claim these variations are realizable at fixed portal couplings.

## Independent constraints and limits

**Analytical and numerical.** In the Z₂ vacuum the tree Higgs trilinear is unchanged. For field h and u=b₂+a₂h²/2, add u²[log(u/Q²)−3/2]/(64π²). Holding v and the zero-momentum curvature fixed removes the first two u derivatives from the trilinear shift. The remaining third derivative gives Δκλ=a₂³v⁴/(96π²mS²mh²)=.0869. The [ATLAS and CMS combined Run 2 fit](https://arxiv.org/abs/2602.23991) observed −.71<κλ<6.1 at 95% confidence varying that coupling alone. The upper displacement from unity is 58.7 times the static shift. This scale comparison omits momentum dependence, wavefunction and other loop effects and cannot replace a collider recast.

**Open.** This real portal adds no CP phase. The quoted order parameter does not calculate sphaleron washout or transport, and fast walls complicate diffusion. [Cline and Kainulainen](https://arxiv.org/abs/1210.4196) add a complex top operator, an extra coupling requiring new checks. The stable heavy singlet's relic fraction was assumed negligible for this fit. A [direct-detection and thermal history check](https://arxiv.org/abs/2505.02408) with that fraction is needed before using this historical point for cosmology. No simultaneous baryon prediction follows. Proper time, expansion, wall propagation, observed frequency and Compton length all rely on metric and unit inputs. Neither duration nor length emerges from order counts. A fundamental metric remains admissible.

**Proved (Lean)** in [Portal.lean](Portal.lean). The fluid conservation identity and scalar work balance (rescaled source 4V), displacement-to-energy algebra and impossibility of exact cancellation by a smaller incident wave follow from the given hypotheses. **Certified (Z3)** in [exact.log](exact.log). Real polynomial checks exclude a short range for the Arb bracket, nonzero yield at zero source and exact cancellation by a smaller wave. An equal, opposite wave cancels, as the explicit witness shows. No solver proves the thermal model, Γ transform or instrumental reach. This self-check uses the inherited target and compares analytic integration, quadrature and expanding evolution. Independent validation of the source remains open.

Replay with `bash singlet/replay.sh` from LAW-0246 or append `--skip-lean`. The runner resolves relative paths from itself, checks the [pre-score freeze](freeze.sha256), uses parent dependencies and compares numerical logs with the parent tolerance. The decisive physical test remains the trace spectrum of a viable, independently fixed transition including its spatial modes.
