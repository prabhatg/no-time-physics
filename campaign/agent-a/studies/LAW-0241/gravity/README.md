# Which part of a record gravitates?

[Initial design](plan.md) · [Supplement](extension.md) · [Expansion code](test.py) · [Results](test.log) · [Source checks](source.py) · [Lean](Source.lean) · [Event-horizon alternative](horizon.md)

**The homogeneous expansion sees the transferred stress even if no one retains the records.** A finite pressureless battery feeding massive excitations and then radiation can only decrease total comoving energy after subtracting an imposed vacuum. Its transfer cannot drive acceleration on its own. The separate [event-horizon comparison](horizon.md) imposes a negative-pressure law instead. The two models do not share a likelihood or a derivation.

## A finite noisy source

Use a coarse-grained comoving frame u in spatially flat FLRW with c=ℏ=1. Model a spent detector or a source coupled to it as pressureless fuel F, output massive excitations S of mass m=20 meV and a cold absorber converting the excitations into free isotropic radiation R. The absorber is a phenomenological sink at rate Γ with negligible inverse reactions. It is not a closed finite-temperature bath. Use opposite momenta for each emission. For each component write ∇_μT_i^{μν}=Q_i u^ν with

    Q_F=−J,    Q_S=J−Γρ_S,    Q_R=Γρ_S.

This is a conserved exchange model in the isotropic mean. The implied damping rate is constant per unit cosmic proper time in the bath frame, not a particle rest-frame lifetime. Emitted radiation can instead represent ordinary matter heat only when that heat is promptly reradiated and free streams. Retained material heat needs its own pressure and transport. The particles could be scalarons in a geometric-optics approximation m≫H. Their production vertex and damping are independently supplied. Neither is implied by the metric action. Compare the recoil problem in [Blackadder and Koushiappas](https://doi.org/10.1103/PhysRevD.90.103527).

For a stochastic realization, one fuel particle of mass 2m√(1+u²) emits a pair of massive daughters of momentum magnitude um, 0≤u≤1 (u now denotes a scalar integration variable). Choose its number distribution proportional to 3u²/√(1+u²). The injected **energy** distribution is then 3u². Independent exponential firing with hazard λ gives J=λρ_F. At fixed population N over Δt, the number released is binomial with probability p=1−exp(−λΔt). For one mass species of fuel energy B, injection variance is B²Np(1−p), and the donor energy fluctuates with exactly the opposite sign. Several species add independent variances at fixed composition. An excitation lost to damping transfers its current energy and momentum to the radiation products. Spatial stress fluctuations and metric perturbations are not evolved. The calculations below solve the isotropic large-population limit. The same source with degenerately labeled outputs removed matches the full stress process, even jump by jump if the random seeds are paired. This assumes no extra memory cost. A reset heat difference needs a separate debit and recipient.

At one donor lifetime and N=1,000 the expected number of retained tags is 632.12 at unit efficiency versus 158.03 at 25%. [Exact checks and numbers](source.log) give count variances and the unknown-efficiency ambiguity. The latter case has 474.09 missing fired tags in expectation. Another 367.88 particles have yet to fire in either case. There is no revocation or false tag in the model. An apparatus that generated readable tags before the chosen horizon of observation still needs timing, receiver and reference resources.

## Coupled dynamics and a sign test

Let ρ*=3M²H*², H*=67.4 km/s/Mpc, M=2.435×10²⁷ eV and x=ln a. Write F,S,R for comoving energy a³ρ_i/ρ*, p=a³P_S/ρ*, j=a³J/(Hρ*), d=ΓS/H. Prime means d/dx. With E=H/H*, imposed vacuum Ω_Λ and v=a³E², use

    F′=−j,    S′=j−d−3p,    R′=d−R,
    v = fixed_dust + F+S+R+Ω_r/a+Ω_Λ a³,
    v′ = −3p−R−Ω_r/a+3Ω_Λ a³.

The code evolves the last line and verifies the algebraic constraint independently. Hence (F+S+R)′=−3p−R≤0. Increasing the damping rate does not erase the transferred heat. Without vacuum the acceleration equation gives ä≤0. At the same initial dust and vacuum, E never exceeds the unconverted value. A tie holds for a cold dust transfer with no damping. Neither the ratio H(z)/H(0) nor the distance-shape score has a corresponding sign theorem. [Lean](Source.log) checks the comoving equations, redshift bounds and finite budget implications. Z3 checks the acceleration sign and exclusions. These algebraic reductions are conditional on the supplied Einstein background equations.

For a cohort born at a′≤a put y=a′/a. Its remaining energy per injected energy before damping is

    W(y)=∫₀¹ 3u²√[(1+u²y²)/(1+u²)]du,   W(0)=3(√2−asinh 1)/2.

Its pressure in the same units is yW′(y)/3, verified under the integral. Expand W=Σ c_n(1−y²)^n with c_n obtained by integrating the binomial series in u²/(1+u²). The expansion variable is at most 1/2. After N terms through n=N the omitted energy fraction is below 2⁻ᴺ. Define B_n by integrating (1−y²)^n over prior comoving injections weighted by survival exp[−Γ(t−t′)]. Then

    B₀′=j−ΓB₀/H,     B_n′=2n(B_{n−1}−B_n)−ΓB_n/H   for n>0,
    S=Σ c_n B_n,     3p=−Σ 2n c_n(B_{n−1}−B_n).

This reduces the continuum redshift history to triangular moment equations. Background and spectral errors are tested numerically at N=24 and 40. The initial null control missed the 10⁻⁶ score tolerance, as recorded in [the extension](extension.md). Tightening integration tolerances repaired it. Code requires absolute 10⁻⁶ agreement for all tabulated outputs and a Friedmann residual below 2×10⁻⁸ on 201 diagnostic points. No interval certification of the numerical history is claimed.

## Observational screens

Adopt the [previous six-bin input](../../LAW-0240/cosmos/README.md) from [DESI DR2 II Table IV](https://arxiv.org/abs/2503.14738). Each [row](desi.txt) contains normalized transverse and radial distances M_i, D_i, their errors and correlation r_i. Use F_i=E(z_i)∫₀^{z_i}dz/E in

    C=Σ(M_i−F_iD_i)²/(σ_Mi²+F_i²σ_Di²−2F_i r_i σ_Mi σ_Di).

Require no worse than constant Λ at the reference parameters up to 10⁻⁷ numerical tolerance, and H(.12) within twice 4.20 of [71.33 km/s/Mpc](https://doi.org/10.3847/1538-4357/ae610a). As a more permissive cold matter comparison, credit all unspent dust and massive rest energy including still-warm quanta. The ratio to fixed baryons should be 5.18747 to 5.54599 as a sensitivity check using [our earlier interpretation](../../LAW-0240/dark/README.md) of [Planck VI](https://arxiv.org/abs/1807.06209). Matching this ratio is no guarantee of cold clustering. The initial 5.36433 is calibrated. It is not a result. These screens omit cross-bin covariances, standard-ruler evolution, growth, heat-coupling limits and CMB likelihoods.

Start at a=1/1100 with .3 total comoving dust of which fraction f of **nonbaryonic** dust is fuel. Set Ω_r=.00009 and Ω_Λ=.69991. At f=.1 and λ=Γ=H*, the present battery, massive and extra radiative densities in ρ* units are .009632, .008165 and .003671. The last is about 41 times the reference radiation today. The thermal channel cannot be assumed hidden from other tests. The [full scan](test.log) gives 0/27 passing the AP shape threshold, 26/27 the H threshold and 16/27 the generous dark screen. The AP threshold compares scores directly. A small increase is not an observational exclusion.

| Model at f=.1 | C | H(.12) | Dark ratio upper |
|---|---:|---:|---:|
| Conversion off | 6.21656 | 71.378 | 5.3643 |
| Primary massive conversion | 6.25705 | 71.232 | 5.1899 |
| Pure radiation at the same hazard | 6.31667 | 71.051 | 5.0317 |
| Primary without vacuum | 427.75 | 43.497 | 5.1405 |
| Flat proper power to massive particles | 6.21344 | 71.362 | 5.3139 |
| Tenfold flat power | 6.21044 | 71.232 | 5.1140 |

In the last two rows J is fixed at one or ten times H* times the initial comoving fuel density, until the reservoir empties. This alternative assumes source regulation. The tenfold source shuts off at a=.77196. A numerical residual near −10⁻¹⁸ there is roundoff. A source held on after exhaustion violates positivity. The unit flat source passes all three screens only in this narrow diagnostic. It still imports Λ, a separate power scale and a dust budget.

## Information cost and the event rate

A massive **pair** has mean energy 2m/W(0), so this source fires J W(0)/(2m) times per physical four-volume. That is not the same as the [white quantum monitor](../../LAW-0240/heat.md). Only if the latter supplies all of this power at Q=m can we set J=νm⁵/(48π²) and infer a jump intensity νK, K=3M²m²/8. At the primary present power that gives ν=7.54×10⁻³⁵ and (νK)^(1/4)=16.09 keV. Counting at M⁴ with that particular per-event energy load could then operate with duty fraction at most 1.91×10⁻⁹³ at this average power. No count in the instrument independently fixes the duty fraction. One white jump corresponds to a minute expected energy, not a massive particle per tag.

The source's physical rates use proper time. The assumed scale factor, distances and momentum cutoff use a metric. Neither duration nor length is obtained from the firing counts alone. An identical fundamental metric with the same records survives. A common rescaling of all clocks and rulers leaves H* times durations, the normalized densities and the shape score invariant. A trusted rate or temperature calibration can break that degeneracy. Reproduce with **bash replay.sh** or **bash replay.sh --skip-lean** using the pinned parent dependencies.
