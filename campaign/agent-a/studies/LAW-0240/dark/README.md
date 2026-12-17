# A primary dark matter test of the scalaron

[Design](plan.md) · [Thermal coefficients](table.csv) · [History](history.py) and [outputs](history.log) · [Incoming phase challenge](adversary.md) · [Code](adversary.py) and [outputs](adversary.log)

**The specified early state overproduces cold energy by about five orders of magnitude.** One scalar datum left free after matching the initial expansion cannot repair this result in the linear transfer test. Two independently adjusted incoming components can reproduce the target if that expansion constraint is relaxed. This is a conditional test of the homogeneous history. The tabulated fit and an imposed conversion of traceless fluid into thermal plasma do not fix the actual reheating history.

## Target and theory

Use the [Planck 2018 cosmological parameters](https://arxiv.org/pdf/1807.06209#page=16), Table 2, base ΛCDM TT,TE,EE+lowE+lensing. The inferred physical densities are ω_b=.02237±.00015, ω_c=.1200±.0012. The central cold-to-baryon ratio is 5.36433. Taking each marginal ±2 standard deviations gives the sensitivity rectangle 5.18747 to 5.54599 for their ratio, without assuming independence or assigning a joint coverage probability. For comparison to the previous study, using H₁₀₀=100 km/s/Mpc and M=2.435×10²⁷ eV gives ρ_b=3M²H₁₀₀²ω_b=1.81057×10⁻¹² eV⁴. These are inferences conditional on a cosmological model. We do not evaluate a CMB likelihood for modified gravity. A prediction of this ratio requires baryogenesis or a supplied reference baryon density. Here we supply it.

The [parent scalaron equations](../../LAW-0239/repairsky/README.md) follow from the dynamical R+R²/(6m²) repair in a flat, expanding metric with vanishing net vacuum density in the simulated era. Adopt natural units. Use Y=Φ−1, x=m times Jordan proper time, V=dY/dx, h=H/m, C=3M²m², r=ρ/C and τ=1−3P/ρ. Then

    dY/dx=V,    dV/dx=−3hV−Y+τr,    dr/dx=−(4−τ)hr,
    (1+Y)h²+hV=r+Y²/4.

Select the positive root. The primary initial condition is the exact traceless-fluid solution Y=V=0 up to a sudden local change of material equation of state at √r=100. This fixes both homogeneous components by assuming no incoming coherent mode. Density, expansion and scalar data stay continuous across the switch. No finite stress impulse is inserted. This is an imposed sudden thermalization idealization, with no microscopic transfer model. A realistic transition can be smoother or start with an incoming scalar. Coordinate x is dimensionless but its proper time and length scales use the supplied metric and mass.

Scalaron dark matter, sensitivity to initial conditions and the need to distinguish tracking from excitation are established themes in [Shtanov 2021](https://arxiv.org/abs/2105.02662), [2022](https://arxiv.org/abs/2207.00267) and [2024](https://arxiv.org/abs/2409.05027). Our tests concern the specified initial conditions and thermal approximation. They do not exclude those theories in general.

## A measured target and a calculated plasma source

Use [Saikawa & Shirai](https://arxiv.org/pdf/1803.01038#page=48), Appendix C, Eqs. C.1 and C.2 and Table 1. The input is a published table of fitting coefficients for calculated Standard Model thermodynamics. It is neither direct measurements of early plasma nor a high-precision table of its trace. At t=ln(T/GeV), evaluate polynomials in ascending powers. The fits give gρ=a(t)/b(t), R=gρ/g_s=1+c(t)/d(t). For zero chemical potentials Ts=ρ+P, so

    w=P/ρ=4/(3R)−1,      τ=4(1−1/R).
    d lnρ/d lnT=(4−τ+dτ/d lnT)/(1−τ).

The second identity follows from dP/d lnT=ρ+P. Using both approximate fits independently need not satisfy that equation. We retain the ratio, integrate the second equation in lnT, and normalize gρ at 100 GeV using the first fit. On the entire tabulation grid from 36.8 GeV to 109.7 TeV the reconstructed density differs from the separate fit by up to 5.09%. Integrate by cumulative Simpson at .0005 spacing in lnT and invert by cubic spline. A separate comparison adopts the independent density fit directly for the time-temperature mapping and uses the same trace ratio. This tests sensitivity to the closure. Both histories conserve fluid energy in the differential equations.

Trace extraction is delicate. At 3 TeV the fit gives τ=.0001165. A change of only about .00003 in R competes with this whole signal. The fitting formula was designed for relativistic degrees of freedom. It need not resolve a small difference between nearly equal densities. A trace multiplied by 1/2 or 2 is a sensitivity test, with no assigned probability. A high-precision anomaly calculation would be needed for a quantitative physical exclusion. No artificial shutoff of the source is used here.

## Cold energy compared with baryons

Solve with n=−ln r/4 and dx/dn=4/[(4−τ)h]. At L=1/√r=400,800 subtract the slowly moving equilibrium E=τr and U=dE/dx=−(4−τ)hr(τ+dτ/d lnρ). Estimate the energy in the oscillating mode by the leading displaced version of the parent estimator

    ρ_osc,0 ≈ (C/4)[(Y−E)²+(V−U)²/Φ] Φ^(−1/2) (T₀/T)³ g_s0/g_s(T).

T₀=.0002348 eV, g_s0=3.91. The estimator assumes small displacement, m≫H at evaluation, entropy conservation thereafter, stable massive oscillations, no additional kick or subsequent dilution and Φ≈1 today. It extrapolates comoving cold energy, without extending radiation domination to today. Later production, decay, isocurvature, structure formation, the metric response at late times and the detector heat bath remain separate issues.

| m, meV | Primary start, TeV | Ratio at L=400 | Ratio at L=800 | Same h, Y=.004 | Linear minimum at fixed h | Start at √r=.1, Y=0 |
|---:|---:|---:|---:|---:|---:|---:|
| 6.3 | 21.235 | 508665 | 507892 | 858672 | 455537 | 94095 |
| 13.4 | 30.966 | 703250 | 702068 | 2369225 | 624593 | 42493 |
| 20 | 37.829 | 1337446 | 1335578 | 4004076 | 997744 | 26096 |

These are ratios to baryons. The primary estimates exceed the cold target by factors of about 95,000 to 249,000. The prior 60–72% spread was a relative change around an already excessive baseline. In the [parent test](../../LAW-0239/repairsky/run.log), the **increment alone** corresponds to about 1.64, 2.38 or 2.84 million times baryon density. Here the same alternative at matched initial expansion yields factors of 1.691, 3.375 and 2.998 relative to the new baselines. Neither this difference nor the original spread is an independent fluid that can simply be added to a smaller background.

The primary evaluation temperatures at L=800 are 76.17, 110.48 and 134.69 GeV. Changing L from 400 to 800 changes the primary ratios by less than .2%. Omitting the equilibrium subtraction changes them by less than 3%. Substitution of the direct fit changes them by less than .8%. The half and double trace variants give factors .247–.254 and 3.85–4.06. The largest sampled scalar-to-fluid energy ratio across the twelve main histories through evaluation was below 4×10⁻⁶. All twelve tightened DOP853 integrations agreed to 10⁻⁶ relative on the projected ratio. These are numerical checks, without an interval guarantee for the evolution or an error model for reheating or the trace.

## Why one knob can be insufficient

Fix r=10000 and h=100 at the preparation. The constraint forces V=Y²/400−100Y. Linearizing about the ideal radiation background to first order in both the incoming field and trace forcing gives a scalar with h=√r and initial velocity −100Y. In the numerical linear transfer test we keep the trace-corrected fluid relation between r and x while neglecting scalar backreaction. Let **b** be the two final quadratures from zero initial field after equilibrium subtraction, and **d** the homogeneous transfer of (1,−100). At fixed final r, any starting Y=y gives

    |d|² |b+y d|² = det(b,d)² + (b·d+y|d|²)².

Hence the squared amplitude has a nonzero minimum if the forced and homogeneous quadratures are not parallel. The linear minimum in the table uses the numerically integrated vectors. The full nonlinear evolution at those optimizing y gives 455431, 625066 and 999111 respectively. This single-point comparison at each mass does not prove a global nonlinear minimum.

Freeing the initial h gives a second parameter. At L=800 plant the target-sized oscillating displacement in either sign with equilibrium velocity, propagate backward and replay the resulting initial conditions forward. All six runs recover 5.36433 to 10⁻⁴ relative. At 20 meV one fitted choice has initial Y=.00113758 and V=−.146978 with Δh=.016602. Across the cases ΔH/H is only about .00014–.00017. Matching nominal expansion imprecisely therefore leaves a sharp ambiguity. This is a fit using the endpoint in its own preparation. It gives no evidence for the incoming state. The forced equilibrium subtraction itself has higher adiabatic corrections, particularly important near a finely canceled signal.

## Independent challenge, scales and replay

This internal physical audit used the parent action, equations, rounded comparison numbers and initial rivals. The new thermal input, reconstruction, integration and two-component transfer are separate calculations. [Lean](Dark.lean) proves five reduced algebraic statements including projection, amplitude exclusion and two-control cancellation. [Z3](checks.py) checks four exclusions and two witnesses including collinear cancellation. The fits, quadrature vectors, dynamics, tabulation and physical state choice are outside the proof. Use **bash replay.sh** or **bash replay.sh --skip-lean** with the parent packages. Numerical logs compare at relative 10⁻⁵ and absolute 10⁻¹². The algebra and solver labels are checked separately.

No count observation enters this likelihood comparison, and no lab gain, absolute arrival offset or record intensity is estimated. At fixed thermal history with the detector disabled the cold ratio is independent of ν. It is invariant under common rescaling of every dimensional input according to its mass dimension, and under a common translation of the coordinate with the preparation fixed by density. The respective Fisher scores are zero for a fixed-noise observation of this ratio in that model. Independent variation of m/M or of thermal scales relative to M is a physical change. The energy scale of the plasma table, baryon density and today's thermal calibration remain external. Durations use metric expansion and lengths use proper-volume dilution. A fundamental metric with identical records survives.
