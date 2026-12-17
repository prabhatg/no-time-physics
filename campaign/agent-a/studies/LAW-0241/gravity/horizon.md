# Does an event-horizon energy fit the observations?

[Extension protocol](horizon-plan.md) · [Numerical test](horizon.py) · [Output](horizon.log) · [AP data](desi.txt) · [Different finite-source model](README.md)

**A fit depends on the matter density assumption.** Replacing a Hubble-size cell with a future event horizon and setting the conventional coefficient to unity gives a worse AP shape at the inherited matter density. Allowing that density to move changes the conclusion. Nothing in these expansion measurements counts bits without a conversion postulate.

## Conditional model

Take [Li's 2004 proposal](https://arxiv.org/abs/hep-th/0403127) in a flat universe with separately conserved pressureless matter, radiation and a dark component. Use light speed one, c>0 a dimensionless model coefficient, M the reduced Planck mass, x=ln a and L=a∫ₜ^end dt′/a(t′) to the future endpoint. Impose

    ρ_h=3 c² M²/L²,      Ω=ρ_h/(3 M² H²),       dL/dt=HL−1.
    w_h=−1/3−2√Ω/(3c),  d ln ρ_h/dx=−2+2√Ω/c.
    Ω′=Ω[(1−Ω)(1+2√Ω/c)+Ω_r].

The last two equations follow by continuity and Friedmann evolution. They assume a dark stress with this pressure. Dumping entropy into a radiation bath would give a different conservation law. The Friedmann ratio E²=(1−Ω₀−.00009)a⁻³+.00009a⁻⁴+ρ_h/(3M²H₀²). The integration checks H₀L/a=c/√Ω₀+∫₀ᶻdz/E through z=2.33. The future condition is not automatic for arbitrary dark components. Here Ω grows toward one by the last equation, and d ln(L/a)/dx=−√Ω/c. Therefore the remaining comoving fraction is ≤exp(−x√Ω₀/c) for x≥0. At x=80 the uniform ceiling for the scanned ranges is 4.74×10⁻⁸. For c<1 the asymptotic H grows as a^(1/c−1) so the future endpoint is at finite proper time on this extrapolation. External future physics could change the boundary. The calculation provides no local construction of such an event horizon.

## Comparison with data

Use the six anisotropic DESI DR2 ratios and the H(.12) chronometer as in [the parent](../../LAW-0240/cosmos/README.md) and [finite-source test](README.md). The score is AP shape C plus [(H(.12)−71.33)/4.20]². Fit c in [.2,3] and Ω₀ in [.4,.9] where freed. These are retrospective bounded numerical fits. The present fractional radiation density is held fixed even when H₀ is varied. A value of zero in the code's c column denotes the separate constant-Λ control only.

| Treatment | c | Ω₀ | H₀ | w₀ | C | H(.12) | Total score |
|---|---:|---:|---:|---:|---:|---:|---:|
| Λ fixed | — | .69991 | 67.4 | −1 | 6.21656 | 71.378 | 6.21670 |
| Horizon fixed | 1 | .69991 | 67.4 | −.8911 | 9.25655 | 72.317 | 9.31172 |
| Fit c | .86958 | .69991 | 67.4 | −.9747 | 8.87806 | 71.698 | 8.88572 |
| Fit Ω₀ | 1 | .73215 | 67.4 | −.9038 | 6.07506 | 71.837 | 6.08965 |
| Fit c and Ω₀ | 1.00753 | .73241 | 67.4 | −.8996 | 6.07255 | 71.867 | 6.08889 |
| Fit all | 1.01721 | .73262 | 66.860 | −.8943 | 6.07134 | 71.330 | 6.07134 |
| Λ fit Ω₀ and H₀ | — | .70049 | 67.362 | −1 | 6.21546 | 71.330 | 6.21546 |

The unity prediction fails the parent no-worse AP rule at fixed Ω₀ but passes when Ω₀ is fitted. The fitted difference of .144 in the last two rows with another parameter is weak. This is neither evidence for a horizon record population nor a rejection by a full likelihood. H₀ follows from one datum if free. Survey systematics, cross-bin covariance, supernovae, growth and CMB perturbations do not enter. The fit c>1 cannot be an occupied fraction c² of a single saturated bit budget under the following extra hypothesis.

## What record density is identifiable?

**Additional hypothesis.** Assign the de Sitter bit count 8π²M²L²/ln2 to the cell (4π/3)L⁴ and the effective temperature 1/(2πL). This is a de Sitter extrapolation to evolving L and a stipulated throughput per crossing, not a bound on cumulative writes derived from entropy. Resetting a fraction f of that capacity produces a *cost* 3fM²/L² per spatial volume. Equating that energy to the separately conserved dark component requires f=c². This identification assumes a source and a stress prescription not delivered by Landauer's principle. The corresponding intrinsic density R is

    R=(6π/ln2)c²M²/L²=(2π/ln2)ρ_h.
    R/(3M²/L²)=9.06472 c²,    R/(3M²H²)=9.06472 Ω.

Holding today's Ω fixed means today's density is independent of c even though the horizon is different. At Ω=.69991 the conditional density today is 6.34449 times today's critical energy density expressed in natural units. If f is freely time dependent, the c inference below has no simple occupancy interpretation.

**Conditional Fisher design.** Treat (M_i,R_i)=(D_M/r_d,D_H/r_d) in each bin as a Gaussian vector of known covariance Σ_i with mean b_i(F_i,1), F_i=E∫dz/E. Profiling out independent b_i gives the contribution

    I_i = b_i² (∂F_i)(∂F_i)ᵀ / [σ_M²+F_i²σ_R²−2F_i r_i σ_M σ_R].

Evaluate b_i by projecting the data on (F_i,1) with metric Σ_i⁻¹. Add the outer product of ∂H(.12)/4.20. Use log coordinates (c,Ω₀,H₀), centered differences at two steps, requiring 10⁻⁴ relative convergence with 10⁻⁷ absolute floor. At c=1, Ω₀=.69991 and H₀=67.4 the plug-in information for log c is 12.03 with other cosmological parameters fixed, 8.09 profiled. For f=c² the formal profiled information is 2.02 at f=1, a boundary for a literal fraction. For log R_today take the reciprocal variance along (0,1,2), yielding 66.28 after profiling with fixed M and the clock unit. For R_today itself divide by R_today². This local design estimate uses the expansion calibration. It does not describe a direct record measurement.

Without the calibrated clock the AP shape ignores H₀ and absolute log-density information after profiling H₀ vanishes. With an unknown factor multiplying R to give ρ_h, multiplying R by g and dividing the conversion by g preserves the entire history and gives a null direction even with the clock. These histories import cosmological proper time, stellar ages and metric radii. A fundamental metric with identical records remains allowed. A finite entropy in one horizon does not select an order of events, calibrate one tick, or determine a spatial arm.
