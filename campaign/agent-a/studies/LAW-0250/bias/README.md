# Nonlinear screening, paired heat and surviving baryons

[Agent B #537](https://github.com/prabhatg/no-time-physics/pull/537), questions 3 and 5 · [Protocol](protocol.md) · [Lean](Nonlinear.lean) · [Arb and Z3](check.py) · [Output](check.log)

**A paired escape survives nonlinear response. Its heating rate and baryon yield remain undetermined by equilibrium diffusion.** The large quantity near 563 in [LAW-0249](../../LAW-0249/ignition.md) was the drive d=φ̇/(fT). The balanced charge potential w=μ/T stayed zero. Distinguishing them matters.

## Single current without linear response

Let C=(aT)³, X=C n(w) the comoving winding, n=p′ for an even convex pressure increment p(w) in units T⁴, p(0)=0. Define F(n)=nw−p(w), so d(CF)=w dX−p dC. Assume nondecreasing C and a single deterministic reaction entropy H obeying dH=(d−w)dX≥0. On an increasing piece with |d|≤D,

    ΔH ≤ D ΔX − Δ(CF) ≤ C_f p(D) + C_i [ F(n_i)−D n_i ].

The second inequality is convex duality. Reflection handles a decreasing piece. If initially |w|≤D, the bracket is maximal at −D. Thus ΔH≤2 C_f D n(D), and from zero charge ΔH≤C_f p(D). A monotone current towards equilibrium preserves the potential cap for nondecreasing C. For s≥40T³ divide the coefficients by 40 to bound the fraction of final entropy. Contracting C or changing the function p requires retaining the associated work terms. These assumptions exclude vacuum and nonthermal stages.

Use c=4/79 from the [neutral plasma calculation](../../LAW-0249/anomaly/README.md). Compare p=c(w²/2+w⁴/(4π²)) and n=2c tanh(w/2). These trial laws agree to first order in n. Neither is a measured large-bias Standard Model pressure. In the second case even unbounded initial w permits ΔH≤2c C_f (2D+2 ln 2) because |n|≤2c and F≤4c ln 2. At D=.1 the quartic per-piece cap is 2.535×10⁻⁵ of final entropy, sharper than the earlier .00005064 because we assume noncontracting capacity. At D=563 both bounds exceed unity. The original numerical exclusion cannot be extrapolated.

## One kinetic law for heat and charge

Take a homogeneous set of two-state slots of total density 4cT³ with states ±1/2. The polarization z gives n=2cz and w=2 atanh z. At fixed or adiabatically redshifting capacity replace a slot at rate γ through reaction label ℓ=±1 with probability (1+ℓε)/2. Draw the new sign with mean ℓt, t=tanh(d/2). Forward/backward rate ratio including populations is exp(ℓd−w). Thus each channel has nonnegative entropy production. At zero drive and zero charge the jump variance per volume and time is 2cT³γ, so γ=Γ_diff/(2cT³). The label sum drives charge and the difference gives inflaton work divided by T d,

    z′=γ(εt−z),     work/(T d volume time)=2cT³ γ(t−εz).

Here prime denotes proper time derivative. At fixed bias z_eq=εt, stationary entropy production per volume and time is 2cT³ γ d t(1−ε²). At exact balance both charge and chemical potential vanish from a neutral start. At |ε|≤.01 the static reduction is at most .01%. Neither case satisfies the one-current hypothesis. Exact cancellation of mean baryons need not eliminate heating. With growing C, equation for z instead contains −z C′/C from dilution of old charge by fresh neutral slots. The stationary comparison assumes negligible dilution.

At d=563 heat relative to the balanced linear extrapolation is 2t/d=.0035524. Replace every attempt rate by γ/(1+d²) and the same equilibrium diffusion, susceptibility and detailed balance now give 1.121×10⁻⁸. Thus neither a large-bias heating rate nor a cold seed follows from linear calibration. In a controlled analogue measure the total attempted flips and the label-weighted net flips versus d. At d=10 the rival rates differ by 101. No laboratory sensitivity for measuring cosmological large-bias sphalerons is established.

## An analytic freeze-out test

Take radiation domination near T_r=135 GeV, g*=106.75, M=2.435×10¹⁸ GeV and H_r=√(π²g*/90) T_r²/M. Keep entropy per comoving volume constant. Approximate the [broken-phase diffusion fit](https://arxiv.org/abs/1404.3565) by γ=(79/8)T_r exp(.83 T/GeV−147.7), T decreasing locally at H_r T_r. In the resulting exponential model γ=b exp(−bτ), b=.83 H_r T_r/GeV=2.8694 meV. At τ=0 the fitted temperature is 137.26 GeV. Extend the exponential mathematically over all τ. This is a freeze-out window approximation. Constant c, prefactors, expansion and the unlimited tails are assumptions.

The integrating factor gives z_final=ε∫γ exp(−γ/b)t(τ)dτ. For d=D cos(ωτ+θ), substitute y=exp(−bτ) to obtain

    z_final = ε D Re[exp(iθ) Γ(1−iω/b)]/2 + error,    |error|≤|ε|D³/24.

This follows from |x−tanh x|≤|x|³/3 by integrating tanh². The weight integrates to one. For exact balance or zero drive the frozen yield vanishes. Use η=7.04 × 3 × 2c z_final/(2π²g*/45), assuming three baryons per winding, conserved late baryon number and the supplied entropy conversion. The target is 6×10⁻¹⁰.

| D=10⁻⁵, best phase | Attenuation | Required imbalance | Maximum η at 1% imbalance |
|---|---:|---:|---:|
| Constant drive | 1 | .002627 | 2.284×10⁻⁹ |
| √6 H_inf=.78384 meV | .94183 | .002790 | 2.151×10⁻⁹ |
| m=5 meV | .21427 | .012262 | 4.893×10⁻¹⁰ |

The best phase is minus the gamma-function argument, respectively 0, −.14981 and −.03786 radians. The illustrative ±1.9 shift in the rate exponent moves the sampled phase by ±.519 or ±3.311 radians for the oscillatory rows. A sign choice is unsafe without a predicted phase. The cubic correction relative to the leading maximum is below 4×10⁻¹¹ at this D. At D=10⁻⁷ even constant best-phase drive needs over 26% imbalance. Thus a small imbalance can work in a conditional regime. It does not establish a common dynamical history, a physical second anomaly, or a baryogenesis prediction. The [previous trajectory-specific failure](../../LAW-0249/cosmology.md) stands.

Run `bash replay.sh` and `bash replay.sh --skip-lean`. Eight Lean results check endpoint algebra, slot fluxes, stationary heating and elementary bounds. Four Z3 exclusions and two examples augment the check. Arb at 128 and 192 bits encloses the trial coefficients and complex gamma transfer, with rounded displays. The Legendre transform and integrating factor are analytical. No likelihood is fitted. Reaction labels and order can establish signed activity, while the rate, physical volume, oscillation phase and lengths use a supplied metric. A fundamental metric remains possible.
