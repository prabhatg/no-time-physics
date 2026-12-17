# A controlled failure of the two-current model

[Full grid](paired.log) · [Sections](events.log) · [Passage](passage.csv) · [Late run](late.log) · [Linear response](trial.log) · [Charge](asymmetry.log)

## Equations and exposure to extrapolation

Use the [Jordan hilltop and plasma matching of LAW-0248](../LAW-0248/dynamics.md), with the [two currents](transport.md) at equal weight and n=0. Work in GeV. Let C₀=3M²m², x=mt_J, q=φ/(2M), l=q′, Y=R/(3m²), V=Y′, N=ln a, h=N′, u=H₀/m, K=2l²/3, U=u²(1−q²)², b=ρ/C₀, F=(ρ−3P)/C₀. The equations are

    (1+Y)h²+hV=b+K+U+Y²/4,     Y″+3hY′+Y=4U−2K+F,
    q″+(3h+g)q′=3u²q(1−q²),      g=kT³/(2mf²),
    b′=2gK−h(4b−F),              T(sa³)′=2C₀a³gK.

Take the expanding root. Use M=2.435×10¹⁸, H₀=1500²/(√3 M), m=5×10⁻¹², k=18(.0335)⁵, f=10⁶. At a=1 set q=10⁻¹⁶, l=u q(√21−3)/2, Y=4u², V=0. This growing displacement and the positive preparation T=1 are assumed. Also compare the two zero-temperature continuations. No field or momentum reset, duration parameter or fit to the cold abundance enters these equations. The equilibrated friction uses the [high-temperature diffusion scale](https://arxiv.org/abs/1404.3565) as a resource assumption for two fictitious channels. The [cold-start tests](ignition.md) invalidate a physical reading of this extrapolation.

[Code](paired.py) integrates ln q,l,T,Y,V,N using DOP853. T′ follows by dividing the energy equation by heat capacity. We spline ρ/T⁴, trace/T⁴ and (dρ/dT)/T³ separately from a shared pressure construction. Interpolation consistency is approximate. For T<.005 the ideal 10.75 continuation serves only to test ignition. The [thermal builder](flow.py) retains the earlier phenomenological low-temperature correction, [EW input](https://arxiv.org/abs/1508.07161), [EOS2018 hot input](https://arxiv.org/abs/1803.01038) and correlated sign stresses. A microscopic equation of state with joint covariance is missing. The ± curves shift both the EW heat capacity and the hot trace. The fitted [10 TeV rivals](hot/README.md) address a different initial state.

| Central event | x | N | T in GeV | q |
|---|---:|---:|---:|---:|
| Seed cooling through QCD reference | 20.59 | 2.197 | .155 | 5.69×10⁻¹⁶ |
| Heating through QCD reference | 361.95 | 38.619 | .155 | .00187 |
| Heating | 417.37 | 44.515 | 170 | .16976 |
| Thermal maximum | 486.85 | 50.333 | 274.38 | .73143 |
| First downward acceleration zero | 518.86 | 51.602 | 255.67 | .90750 |
| Cooling | 569.64 | 52.350 | 170 | .99979 |
| Late matching | 5200 | 54.525 | 20.59 | ≈1 |

The peak precedes the end of inflation. The exit finder restricts the search for Y/2−h²=0 to q<.97. Ignore any event caused by that cutoff. On cooling at 170 the rolling energy is .00011369 of the bath. Only a factor exp(176.281245201−176.281160320)=1.0000849 in comoving entropy remains. This chronology differs from the earlier 1.15532 factor. The charge bound tests that earlier demand separately. The sampled bias columns cover x=350 to 900. The full-path minimum and bias rows in events.log expose the much larger preheating violation. A suffix 0,1 orders passages at one temperature. Missing probes give −1, zero entropy gives ln S sentinel −999, and the minimum field ratio uses a 10⁻¹⁰⁰ denominator floor. Proxies on cold, pre-exit or unfinished branches have no relic interpretation.

## Why does the cold density change so much?

Use C for the cold energy per entropy in units of .4374643 eV, held out of the evolution. The screening grid uses the late quadratic proxy C₀[(Y−F)²+V²+3h(Y−F)V]/(4s×target) at x=5200.

| Change from central | C proxy |
|---|---:|
| None, then half step | 1.529715, 1.529715 |
| f/4, f/2, 2f | .001075, .74189, 29.24 |
| 4f, unfinished with field/bath=.01028 | 444524 |
| k coefficient 15, 21 | 1.59024, 1.44315 |
| m=4, 6 meV | 2.89538, .66718 |
| Coherent pressure +, − | 2.30341, .87635 |
| Saturation or low-temperature suppression | No radiation era within run |

No completed grid test passes the 1% proxy window. There is room for tuning between points. The plasma spread alone prevents any precise parameter inference. At fixed realized h the trace oscillator is linear. Integrate its F response from rest, subtract F and F′ from this response, and assign the initial state and remaining evolution to the rolling source. The quadratic norm of their sum at x=1600 in [the tighter integration](noise.log) gives

    C ≈ 0.000000658 (rolling) + 1.532917 (bath) − 0.001969 (cross term) = 1.530948.

This projection isolates coherent forcing near the scalaron frequency in an expanding background. Removing a source self-consistently would change h. No theorem of universal plasma dominance follows.

[Late solver](late.py) neglects the rolling energy below 2×10⁻²² of the bath at handoff, carries b,Y,V to 1 GeV with [compiled DOP853](propagate.cpp) and evaluates the improved norm of [LAW-0244](../LAW-0244/late/README.md). Two step caps .32 and .22 give relative change 3.71×10⁻⁶ or less, C=1.529881 refined. Neither truncation nor the initial state is interval-enclosed.

For clarity, normalize a=1 at 1 GeV only in the estimate. Put p=Y−F, L²=p²+V², E=L²+3hpV−p³/2−3Fp²/4, Q=a^(3/2)√E and S=√b_initial. Assume conserved bath, |F|≤b, |F_b|≤2, S≤10⁻⁵, Q_initial≤.009 S and the small branch. Reuse the [energy identity](../LAW-0248/Tail.lean). The earlier 4.5 S² bound still holds with signed F. Indeed b_N=F−4b≤−3b, |F_N|≤−2b_N. On Q≤.01 S, L≤.001 the same absolute-value bounds with |F|≤S²a⁻³ give L≤.02 S a^(−3/2), h≤2.04 S a^(−3/2). Then

    |Q_N| ≤ 1.1 a^(3/2)|F_N| + 7 S a^(−3/2)Q.

Integration by parts bounds the first contribution by 4.4 S² and the second by 7 S²/150. This strictly closes the bootstrap. [Arb](cert.log) checks 15,552 spline cells through the cold range. Taking S≤2.24×10⁻⁷ and Q_initial≥1.325×10⁻¹¹, relative amplitude drift ≤.01705 implies C>1.47 for initial C≥1.529. The budgets above 1 GeV in the log are arithmetic diagnostics. On final cooling the central averaged cold/bath ratio is 5.40×10⁻⁹ at 155 MeV and 1.78×10⁻⁷ at 5 MeV. No numerical phase evolution below 1 GeV or nuclear network is claimed.

## Noise, curvature and a baryon sign test

[Linear test](trial.py) uses the [parent pivot convention](../LAW-0248/pivot/README.md). Match .05 Mpc⁻¹ by entropy conservation with g_s today 3.91 and T₀=2.348×10⁻¹³ GeV. The mode leaves at N=24.979, φ=1.869×10¹¹ GeV. The vacuum growing-mode calculation gives A_s≈1.69×10⁻⁴⁸ and n_s=1−(√21−3)≈−.583. It fails even if one grants ignition.

On the nominal background ask how much independent power the hot noise adds. For local Markov forcing with covariance 2ΥT per physical volume and time, the l kick has dimensionless variance per dx per log wave number gT(k_phys)³/(4π²M²m²), with k_phys=k_today exp(N_today−N). A compensating db=−4l dl/3 conserves energy to first order. Compute two gradients W on the fixed-bath section at reference x=1100, one for N and one for ln[(Y−F)²+V²]. In coordinates q,l,b,Y,V,N take W_b to cancel the gradient along the flow. Evolve W′=−W times the flow Jacobian backward. Integrate the outer product of W_l−4l W_b/3 against the kick variance. This gives a curvature estimate and a cold isocurvature proxy at equal radiation density. Derivatives use the underlying energy splines.

| Hot interval | Curvature power | Cold log power | Correlation |
|---|---:|---:|---:|
| Both sides of 170 GeV and hotter | 5.45×10⁻⁷⁴ | 4.38×10⁻⁷² | −.0246 |
| Both sides of 130 GeV and hotter | 3.39×10⁻⁷³ | 4.41×10⁻⁷² | −.0147 |

The bands are nested. Across the integration k_phys/H<5.5×10⁻⁹. The maximum response to unit translation along x stays below 2×10⁻⁸ and 3×10⁻⁵ respectively in the two [replay runs](trial.log), below 5×10⁻¹⁰ and 4×10⁻⁷ in the last [tighter run](noise.log). No cold-stage stochastic source, full finite-k metric perturbations, nonlinear noise drift or CMB transfer is included. The cold proxy is negligible relative to observed scalar power and could dominate this failed model's own tiny curvature. The small absolute power cannot certify acceptable isocurvature.

Exact balance gives zero mean baryon asymmetry. Instantaneous equilibration at the 170 GeV cooling section would require ε≈.00205, costing only .00042% of static heat. [Delayed readout](asymmetry.py) tests the assumption. Evolve the coefficient of comoving B per final entropy to first order in ε from zero at 155 down to 130 GeV, relaxing toward 3χv a³/S_final with rate (79/8) T exp(.83 T/GeV−147.7+δ) from the [broken-phase fit](https://arxiv.org/abs/1404.3565). Use exponential midpoint updates and compare two steps. The [log](asymmetry.log) gives 1.397×10⁻¹⁰ per ε at δ=0, requiring .623 for 8.7×10⁻¹¹. Shifts −1.9 and +1.9 give .228 and −1.54. Even the sign is fragile. Depth exceeds 290,000, erasing the initial condition. The 120 GeV rows extrapolate the rate. This test changes the charge readout while keeping balanced T³ heating fixed. It cannot establish a consistent common kernel, and order-one imbalances invalidate the perturbative inference.
