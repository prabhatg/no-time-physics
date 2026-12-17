# What excludes a primordial preparation?

[Initial protocol](plan.md) · [Gaussian calculation](audit.py) · [Results](audit.log) · [Exploratory exit](release.md) · [Exit calculation](release.py) · [Exit results](release.log) · [Lean](Iso.lean) · [Parent](../../LAW-0244/history.md)

**An exactly stationary Jordan vacuum followed by sudden conversion to pure radiation can overproduce the scalar even when the initial scalar energy is subdominant.** A separate isocurvature check limits fluctuations of a frozen initial mode in a specified radiation control. Neither argument supplies a unique state. I received the parent masses, abundance degeneracy and preparation question. The independent radiation transfer below does not assume the main study's numerical evolution.

## Why a high inflationary scale cannot be inserted freely

Use reduced Planck mass M and the quadratic metric action in units ℏ=c=1. Set Φ=1+R/(3m²) and q=√(3/2) M ln Φ. The Einstein potential near the positive branch is U=3 M² m²(1−1/Φ)²/4. At large Φ the single-field leading slow-roll result is P_R≈N²m²/(24π²M²), from H_E≈m/2, ε≈3/(4N²) and P_R=H_E²/(8π²M²ε). With 55 e-folds this gives 6.35×10⁻⁵⁹ at 5.43 meV and 8.62×10⁻⁵⁸ at 20 meV, far below 2.10×10⁻⁹. The small-field quadratic limit has ε≈2M²/q²≫1 for |q|≪M. See [Shtanov, Secs. 4–5](https://arxiv.org/pdf/2207.00267#page=9) for other inflationary sectors and scalaron isocurvature.

For flat FLRW with Jordan u=H_J/m and ε_J=−Ḣ_J/H_J², Φ=1+2(2−ε_J)u² and H_E=H_J(1+Φ_N/(2Φ))/√Φ where N=ln a_J. Thus if ε_J≤.1 and |Φ_N/Φ|≤.1, H_E/m<.54. At stationary de Sitter H_E/m=u/√(1+4u²)<1/2. This is a geometric bound for the unchanged quadratic gravitational term, independent of the chosen constant vacuum energy. It does not apply to arbitrary fast evolution, modified gravity or a different normalization of the perturbation. A light canonical spectator of effective mass much less than H_E, negligible mode mixing and a known transfer still needs to be justified. For example a fixed positive Jordan vacuum shifts the stationary minimum, giving effective curvature m²/Φ, distinct from the vacuum mass m². Additional fields can source fluctuations, transfer curvature into entropy modes, or change the thermal history.

## Exploratory sudden-exit test with backreaction

Assume a separate Jordan vacuum of density 3 M² m² u² on its exact de Sitter solution, instantly converted at fixed total matter density to equilibrium traceless radiation with g=106.75. No surface impulse acts on the scalar. Before and immediately after conversion Y=Φ−1=4u² and V=dY/d(mt_J)=0. The Einstein-frame ratio U/(ρ_rad,J/Φ²)=4u² rules out immediate radiation dominance at u≥1. Setting Y and V to zero instead at the same radiation density would give the same initial Jordan H but different curvature, and would violate continuity for this vacuum exit.

Even at u≤.02 there is a problem. Assume adiabatic expansion, exactly traceless matter thereafter and no further entropy injection or scalar decay. Use h=H_J/m, r=u² exp(−4N) with N=0 at conversion. The equations are (1+Y)h²+hV=r+Y²/4, Y′=V, V′=−Y−3hV, h′=Y/2−2h², with prime in mt_J. Specialize the [parent modified energy](../../LAW-0244/late/README.md) to

    L²=Y²+V²,  E=L²+3hYV−Y³/2,  Q²=exp(3N)E.
    E′+3hE=−6h²YV−3hY³/2,  Q₀²=16u⁴(1−2u²).

On a continuation interval with L≤10u² exp(−3N/2), put W=u exp(−3N/2). Then L≤.2W, r≤W². Testing the positive constraint root at 1.2W gives h≤1.2W and .95L²≤E≤1.05L². Consequently |d ln Q²/dN|≤(3h+1.5L)/.95≤4.2W. Integrating yields |ln(Q²/Q₀²)|≤2.8u and improves L≤4u² exp(1.4u−3N/2)/√.95, strictly closing the assumed bound. The trivial u=0 case requires no estimate. The finite integral guarantees convergence, even if the scalar comes to dominate. The asymptotic cold projection is 3M²m² Q²/4 per initial comoving volume. Dividing by s_R=4ρ_rad,J/(3T_R) gives

    ρ_cold/s ≥ 3 T_R u²(1−2u²) exp(−2.8u) ≥ .94 × 3 T_R u².

For T_R≥170 GeV, u=√(π²g/90) T_R²/(M m)≤.02, this exceeds the [parent yield](../../LAW-0244/late/README.md) .4374642961 eV by at least **6.12×10⁷** for 5.43 meV or **4.51×10⁶** for 20 meV. The direct .6 e-fold checks at 170 and 250 GeV compare step ceilings .001 and .0005. The counterexample with no initial scalar stays at zero for this ideal traceless matter. This is a failure of one specified exit. A realistic trace, noninstantaneous reheating, a rolling state, or a large entropy increase requires another calculation. The calculation has no exclusion power over such histories without new bounds.

## Independent transfer and coherent phase

As a different control, take a light Gaussian spectator in the inflationary vacuum. Give its frozen displacement a scale-invariant amplitude H*/(2π) per log wavenumber, uncorrelated with the adiabatic mode. Let G encode its unknown linear transfer to the small-field canonical displacement in an early radiation era. Neglect gradients on the large scales of interest and let the regular frozen mode evolve in a **prescribed** radiation background with constant g=106.75. This is a normalization model and a separate preparation from the sudden exit. Here H*=H_E at horizon exit for the simplest Einstein canonical prescription. A constraint on G H* cannot directly be read as a constraint on H_J.

For x=mt and H=1/(2t), q(x)=q_i 2^(1/4)Γ(5/4)x^(−1/4)J_(1/4)(x). At large x the envelope is D q_i x^(−3/4), D=.86004. The initial amplitude producing one target from this free mode is

    q★ = √[2(ρ_cold/s)(2π²g/45)(M m/(2√(π²g/90)))^(3/2)]/(mD).

The independent differential equation and Bessel evaluation agree to better than 10⁻⁷ after rescaling at x=200. The result presumes a frozen regular solution extending to x≪1, no anomalous forcing of the perturbation, and conserved comoving entropy. The temperatures at H=m are 1966 and 3773 GeV. The q★ values are 2.246×10¹² and 1.621×10¹² GeV respectively.

Normalize the final two quadratures by the target. Write the coherent vector (X,Y_c)=(a+b,Y_c), with a the frozen displacement contribution and (b,Y_c) an independent deterministic drive of squared length B². Add Gaussian perturbation δ only along a, variance v. On a uniform-radiation slice set the observed mean X²+Y_c²+v=1. The fractional cold density fluctuation is exactly 2Xδ+δ²−v. Thus X²≥1−v−B². With the parent's **electroweak-only** B²=.00039080723 at 20 meV, the linear term cannot be hidden by choice of phase. At 5.43 meV, B²≈1 permits a nearly orthogonal drive at linear order. Exact blindness with nonzero noise requires B²≥1−v and an appropriate phase or displacement. Extra deterministic high-temperature driving, a second stochastic direction or a perturbed reheating surface changes the premise. For example (b,Y_c)=(1,1), a=−1 at zero variance has X=0 and unit energy. Two independent noisy directions with variances A≥B₀ instead have linear power at least 4B₀(1−v). A blind direction for one random displacement cannot conceal isotropic noise.

## Observational comparison

Use the [Planck 2018 inflation analysis, uncorrelated CDI](https://www.aanda.org/articles/aa/pdf/2020/09/aa33887-18.pdf#page=47) with n_II=1, β_iso<.038 at k*=.05 Mpc⁻¹ (95%), and [ln(10¹⁰ A_s)=3.044](https://arxiv.org/pdf/1807.06209#page=15). As a conditional screen this gives P_S<8.29×10⁻¹¹. It is appropriate for the scale-invariant uncorrelated linear component comprising all cold matter. The nonlinear case below has different statistics. No corresponding 95% likelihood is inferred there.

Take dimensionless power A=(G H*/(2π q★))² on 1/n≤k/k*≤n, v=2A ln n. Wick contraction of δ² gives pivot power F A² with

    F=∫ dq/q² [1/max(1/n,|1−q|)−1/min(n,1+q)],   1/n≤q≤n,

with q here a wavenumber ratio. Integrating the angular measure dμ/p³ at p²=1+q²−2qμ gives the same integral. A first implementation used an incorrect radial power, returning F≈2013 for n=1000. The infrared logarithm check exposed the discrepancy. The corrected analytic primitives, angular quadrature and piecewise integration now agree, F=27.6310 and 18.4205 at n=1000 and 100. For coherent direction cosine c, compare 4c²A(1−v)+F A² to the pivot ceiling using the small-noise branch.

| Mass | Aligned G H* (GeV) | 20 meV least-sensitive EW-only case | Perpendicular power comparison for n=1000 |
|---|---:|---:|---:|
| 5.43157 meV | 6.42×10⁷ | — | 1.86×10¹⁰ GeV |
| 20 meV | 4.64×10⁷ | 4.64×10⁷ GeV | 1.34×10¹⁰ GeV, needs a different drive |

At the perpendicular point the quadratic piece is non-Gaussian and cutoff dependent. With n=100 the 5.43 meV comparison shifts to 2.06×10¹⁰ GeV. A full perturbation transfer and higher-order CMB statistics are needed. These scales are many orders above H_E for the slowly varying minimal quadratic case with unit transfer. They constrain additional preparation assumptions, without choosing the homogeneous displacement. Test for a CDM entropy component with the predicted correlation and higher moments, and independently reconstruct any reheating transfer before inferring a bound on the mass.

[Eight initial and two exit Lean results](Iso.log) verify reduced algebra and inequalities. Z3 gives ten exclusions and two witnesses in the specified domains. The Bessel solution, inflationary approximation, energy integration and random-field contraction are analytical. Log values and observational conversions are numerical. Run `bash replay.sh` or `bash replay.sh --skip-lean` in the parent environment. Cosmic time is supplied by metric dynamics, lengths by expansion and wave calibration. No order-only duration or distance follows. A same-record fundamental metric is allowed.
