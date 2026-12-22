# Two clock materials and an independent spatial reading

[Forecast](lab-forecast.md) · [Calculation](lab.py) · [Output](lab.log)

**Prospective apparatus review.** A calibrated species difference of .05 in response to a synthetic scale change would be detectable at 99.23% power under the proposed noise model. The same budget has only 22.82% power to tell whether that difference transfers from time to distance. An uncontrolled shift in pinning can reproduce both signals exactly.

## Measurement

Reuse the [0399 optical lattice](../LAW-0399/lab.md) but hold out a spatial reading obtained without timing a propagating signal. Two independent condensate pairs A and B on 32 periodic sites provide relative phases φ and conjugate number differences p. Use lattice spacing and flat wave speed as units. With gap Ω, small phase bias F and velocities checked to stay unity, take

    2H_s = Σ_j [p_j² + (φ_{j+1}−φ_j)² + Ω_{sj}² φ_j² − 2 F_j φ_j]
    Ω_{sj} = Ω_{s0} exp(g_s ℓ_j),    Ω_{A0}=.30, Ω_{B0}=.50
    g_A = 1 + δ/2,   g_B = 1 − δ/2.

Here ℓ is a programmed logarithmic scale change. With common g both periods and continuum length units shrink by the same factor. The differential readings below cancel that factor. An unchanged external lab clock or pixel grid can detect the common drive. A passive change of conformal frame transforms the standards too. This active analog tests the logic of comparing standards only. The drive and trap provide work and momentum. Ideal tunneling conserves total atom number in each pair. [Josephson control](https://doi.org/10.1103/PhysRevLett.129.080402) and [condensate geometries](https://doi.org/10.1038/s41586-022-05313-9) motivate the ingredients. The required precision remains unverified.

1. Use an external oscillator, surveyed sites and flat dispersion measurements to set the units. Track drive settings with spectator transitions and independently characterize the pinning actuators using reference samples. Check the gradient term at nonzero momentum in each setting. A speed change biases the spatial reading. Randomize signs and swap drive paths between A and B. Freeze calibration before comparing materials.
2. **Clock.** Apply uniform ℓ = ±u with u=.05. Displace the uniform phase slightly, release at rest with F=0 and read its mean divided by the launch amplitude at t=1.4/Ωₛ₀. Invert cos(Ωt) on the independently checked first half cycle. Form tₛ=ln(Ω₊/Ω₋)/(2u).
3. **Ruler.** Set ℓ=+u on sites 0–15 and −u elsewhere, then reverse. Prepare a static displacement by ramping F=.02 on sites 0 and 16, checking settling under slower ramps. In each plateau at j=8,24 measure R=[φ(j+4)+φ(j−4)]/[2φ(j)]. The source-free difference equation has transfer roots exp(±κ) with cosh κ=1+Ω²/2. Hence R=cosh(4κ) even with both images present. Read the inverse length z=2 sinh(κ/2), correcting the finite lattice spacing. Form xₛ=ln[z₈₊ z₂₄₋/(z₈₋ z₂₄₊)]/(4u). Spatial data alone supply z. Z3 checks the polynomial recurrence. Direct evolution and a static ring solve reproduce both injected contrasts to 10⁻¹².

## Forecast and counterexample

Use d=(t_A−t_B,x_A−x_B). Assume n=200 independent signed pairs per mode and channel with Gaussian rms .005 temporal and .02 spatial on each mode's log half-difference before division by u. For scale, d ln Ω/d(normalized phase) is −.725 near the nominal setting. The spatial d ln z/d ln R is 1.01 for A and .54 for B. Verify errors directly, especially on weak central phases. Allow 100 reference pairs per mode at .03 slope rms per pair, leaving an independent .003 slope uncertainty per mode common to both channels. With one preparation per sign and whole-array imaging this takes 2,000 accepted preparations, about 2,106 starts at 95% independent heralded retention with individual retries. Baseline, speed, ramp and instrument checks are extra. Log losses by sign. State-dependent censoring, nonlinearity, correlated drift or unresolved branch ambiguity invalidates the forecast.

    d ~ Normal(μ,C)
    C = (2/n) diag[(.005/u)²,(.02/u)²] + 2(.003)² 11ᵀ

Reject μ=0 above the χ²₂ 95% point for dᵀC⁻¹d. For μ=δ1 the noncentrality is δ² 1ᵀC⁻¹1. With shared response the 95% half-width is .02075 in δ or .00104 in log ratio at +u. Power at δ=.05 falls to 74.52% for .01 calibration rms and 60.92% for doubled readout noise.

|Forecast d|ln evidence vs zero, shared δ|ln evidence vs zero, independent δ values|
|---|---:|---:|
|(0,0)|−2.713|−4.066|
|(.05,.05)|8.436|7.083|
|(.05,0)|7.163|6.545|

Each free slope has a normalized uniform prior on [−.2,.2]. Integrate the Gaussian over that interval or square. These are evaluations at forecast data vectors. The last row shows why preferring the simpler model need not establish transfer. **Exploratory diagnostic** at two-sided size .05 gives a 95% half-width .08081 for d₁−d₂. A .05 mismatch needs 1,430 signed pairs per mode and channel for 90% power under the same assumptions.

**Attribution fails.** Z3 permits a nonzero gain split. Explicitly replace gₛ by 1 and multiply the pinning stiffness by exp[2(gₛ−1)ℓ] using the original gₛ. Every quadratic coefficient, flat calibration, spectator reading and held-out response is unchanged if that factor acts on the matter modes outside the monitored controller. An alternative actuator with independently bounded cross-response can test this explanation. Without that bound, more copies cannot identify the mechanism. No measured synthetic slope determines a gravitational Eötvös parameter or the Higgs curvature coupling.
