# Entering the barrier from an electroweak target

[Design](plan.md) · [Numerical evolution](hot.py) · [Scores](hot.log) · [Arb method](tube.py) · [Primary log](tube.log) · [Sensitivity log](sweep.log)

## Pressure as the generating input

Above T₀=170 GeV take x=ln(T/T₀), L=ln(170/.190), p=P/T⁴, f=Θ/T⁴ and e=ρ/T⁴. This f is distinct from Θ/ρ. The high-temperature ansatz is

    f = a exp(−4x)+b exp(−2x)+κ/(L+x)²,
    p = p₀+a(1−exp(−4x))/4+b(1−exp(−2x))/2+κ(1/L−1/(L+x)).
    e = 3p+f.

Use the form of the last term from [Shtanov, Eq. 5.1](https://arxiv.org/pdf/2409.05027#page=10) as an order-of-magnitude model of the anomaly. The other two terms represent constant and quadratic contributions to Θ. This combination is a surrogate. No calculation from the microscopic Standard Model fixes these three coefficients here. The [previous crossover](../LAW-0243/thermal/README.md) uses the [D’Onofrio–Rummukainen table](https://www.mv.helsinki.fi/home/rummukai/sm_data.txt) of interpolated thermodynamics. Match e₀=34.50342350519143, f₀=.5869782958233656 and g₀=.3159615898014326 where g=T⁻⁴ dΘ/dx. Thus 3p₀=e₀−f₀, 2b=g₀−κ(4−2/L)/L² and a=f₀−b−κ/L².

The derivative dp/dx=f enforces thermodynamic consistency, s=T³(e+p) and dℓ/dx=d=1+g/(4e−f)=1/(3c_s²) by conservation. This model includes the expansion response through the constraint. The thermal state is ideal equilibrium with conserved entropy on this segment. Transfer to today's cold abundance still uses [the parent's assumptions](../LAW-0244/history.md).

[Saikawa and Shirai, App. C](https://arxiv.org/pdf/1803.01038#page=47) provide a second comparator through the [fit coefficients](gstar.csv). Near 2 TeV the baseline gives gρ=105.04 and Θ/ρ=.000363 against 104.12 and .000344 from that fit. At 5 TeV the trace fractions differ by almost a factor ten even though the densities differ by about 1%. Subtracting close fitted thermodynamic quantities can greatly amplify errors. Neither curve is a precision trace measurement. No percent-level bound on the true anomaly follows. The interval checks below test specified functions.

## Numerical inverse

Keep the [parent inverse](inverse.py), the 170–140 GeV input and its slow particular solution. At 140 GeV sample 128 equally spaced phases on the unit cold-energy ellipse in the parent coordinates, with target Ω_c h_today²=.1200. Evolve to 170 GeV then to the 10 TeV boundary. At 170 GeV the sampled amplitudes range .01955–1.99604 for 5.43 meV and .98149–1.02115 for 20 meV in target units. Returning one state per mass through both segments gives .999999998 and 1.000000 respectively in density units. The baseline peak H_J/m at the hot end is about 25.69 and 6.98. Thus this experiment crosses H_J comparable to m, outside the late adiabatic limit.

The smallest sampled magnitudes of V at 10 TeV are .06527 and .006962. Setting just that velocity to zero at fixed displacement gives approximately 9.48 million and 2.37 million times target on the projected estimator. Setting both to zero gives about 303,478 and 203,842. These large discrepancies diagnose failure of the preparation. Extrapolating those solutions with the observed late expansion would be inconsistent. The baseline inverse also gives negative velocities at 5 and 20 TeV. No claim is made here that a selected phase or the inherited projection is exact.

## Interval transport over all phases in a box

At 170 GeV use the following closed boxes in Y,V. The same half width applies to both coordinates.

| m (meV) | Y center | V center | Half width |
|---|---:|---:|---:|
| 5.43157422 | 9.34353×10⁻⁷ | −3.65333×10⁻⁹ | 8.23×10⁻⁸ |
| 20 | 6.89038×10⁻⁸ | −7.438×10⁻¹¹ | 2.24×10⁻⁸ |

The widths cover three times the parent amplitude scales 2.73946×10⁻⁸ and 7.43978×10⁻⁹ including the small coordinate correction for Φ near unity. The certificates **start with these boxes**. They do not certify that all possible solutions matching today's abundance pass through them. In particular, large later coherent production or dilution could change the required entry state.

To avoid subtracting large nearby numbers take u=√r, z=2(h−u). With unit conversion C=3M²m², M=2.435×10²⁷ eV and r=eT⁴/C, the equations for increasing x are

    h=u+z/2,
    Y_x=d[Y+(z(u+z/4)−Y²/4)/h²],
    z_x=d[2z−Y/h+(f/e)u].

These follow from the curvature and constraint equations in [the theorem](theorem.md). Initialize z by the positive root. At the end recover V=(Y²/4−z(u+z/4))/h−Yh and X=z(u+z/4)−Y. The [primary real-ball evaluator](tube.py) uses python-flint 112-bit Arb arithmetic, treating the stated decimal inputs as fixed numbers. At each step it encloses the midpoint trajectory by verifying that the interval vector field displaces it strictly less than the box radius over the step. It computes Taylor coefficients of the midpoint trajectory through order 11 by the differential recurrence. The order-12 coefficient evaluated over the full space-time box encloses the Taylor remainder coefficient by Taylor's theorem. Midpoint integrations are repeated for the entire input parameter interval as applicable.

To transport uncertainty without amplifying pure rotations, the symmetric part of the Jacobian has largest eigenvalue

    μ=d[3+√((1+Y/h²)²+((Y²/4−z(u+z/4))/h³)²)]/2.

The symmetric quadratic form bounds the logarithmic growth of Euclidean distance between nearby solutions with the same parameters. Evaluate the upper bound on the midpoint box enlarged by twice the entering error radius R. Each step checks exp(μ_max Δx)<2. Until the first putative exit the norm is therefore strictly below 2R, proving enclosure throughout the step. Add the Taylor ball radii in Euclidean norm at the new midpoint. Positivity, domain, sound speed and final signs are checked on intervals. Machine step proposals are themselves enclosed as real balls. The algorithm is a validated numerical calculation with explicit mathematical arguments, separate from Lean.

| Mass | V at 10 TeV, κ=1, rounded outward | X lower bound | Y lower bound | H=h² lower bound |
|---|---|---:|---:|---:|
| 5.43157422 | [−.07637,−.05442] | .3668 | .00155 | 659.75 |
| 20 | [−.00788,−.00609] | .01556 | .000538 | 48.64 |

The [sweep](sweep.py) repeats with order 14, checks κ=.5 and 2 separately and encloses [.999,1.001]. A single box for [.99,1.01] fails to certify all signs. Four subintervals cover it successfully. This establishes entry throughout that parameter interval, not the entire range from .5 to 2. Even κ=0 leaves a nonconstant quadratic trace contribution and negative sampled V. A truly constant Θ instead permits Y=F and V=0 exactly with radiation plus a constant vacuum component. The zero-source limit is the radiation solution. The detailed trace history matters.
