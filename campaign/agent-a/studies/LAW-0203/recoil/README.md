# Recoil after a rest-only calibration

**Certified finite challenge.** A moving band supplied after matching the rest energy can hide a discrepancy larger than the shallow binding signal's tolerance. The sign even reverses when the negative band and constraint are included at first order. The [sea calculation](sea.md) isolates the regulator dependence. These are checks of independent charge energies. A prediction of the binding deficit also requires a recalculation of the interacting neutral state.

[Forecast](plan.md) · [Arb](star.py) · [Data](star.log) · [Lean](Edge.lean) · [SymPy and Z3](checks.py) · [Off-grid extension](dressed.py) · [Replay](replay.sh)

## Positive band

Use the physical poles, Dirac projectors, transverse vertex and Gaussian photon of LAW-0202. Momentum is in units of the measured rest mass one. Box momentum spacing h=1/4, pitch a=1/128, q=e²=1/8, virtual photon momenta k in hℤ³ with 0<|k|≤2. At fixed total p keep the two positive spin states and every such photon with either transverse polarization and a recoiling positive spin doublet at r=p−k. There are 2,108 photon momenta. Define

    ε_p = √(1+p²),    u_p = ω_p/ε_p,    d_p = ω_p+b/ε_p,
    K_j = 2 sin(ak_j/2)/a,    Ω = 2 asinh(a|K|/2)/a,    Z = aΩ/sinh(aΩ).

Here ω is the free overlap pole. With B=Σ(1−cos ap_j), s=Σsin² ap_j and δ=tanh² a, use cosh(aω)=[√((1−δ)(1+s)+δB²)−δB]/(1−δ)>B. Use ω=ε at a=0. The scalar mass insertion projects β to 1/ε. A common instantaneous point self-energy is removed in this positive-band prescription. At infinite separation spectator factors cancel. A finite separation retains cross terms. The box here regularizes **independent copies** for the asymptotic channel, without taking a separation limit inside a periodic box.

The diagonal energies are d_p and d_r+Ω. Connect only sectors differing by one photon. The spin vertex is α·t for transverse unit t, times (u_p+u_r)/2 and √[q Z(h/2π)³/(2Ω)]. For projector Π_p=(1+(α·p+β)/ε_p)/2 the Clifford identity Π_p Γ_i Π_p=(p,1)_i Π_p/ε_p gives

    Σ_t Π_p α_t Π_r α_t Π_p = S Π_p,
    S = 1−[1+(p·K)(r·K)/K²]/(ε_p ε_r).

Indeed conjugation reflects the four-vector (r,1) along (t,0). Summing the two reflections keeps minus twice the longitudinal and fourth components. With W=q Z(h/2π)³ S [(u_p+u_r)/2]²/(2Ω), the Schur complement on the two spin states is

    F(p,E) = d_p−E−Σ W/(d_r+Ω−E).

It decreases strictly in E below all diagonal photon levels and increases strictly in b. Fix b by F(0,1)=0, giving b≈.001173386. The lowest zero is measured by long-time decay of the no-photon component. Its weight is [1+ΣW/(d_r+Ω−E)²]⁻¹. No moving energy is fitted. The charge, frame, preparation and readout remain supplied. This truncation omits multi-photon states, pairs and corrections to the current. Its eigenvalues resum a selected subset of higher orders.

| P | Free edge | Dressed edge | One-body weight | Speed √[(T²−4)/P²] | Edge change / deep gap | / shallow gap |
|---|---:|---:|---:|---:|---:|---:|
|1|2.236057|2.234977|.998619|.997557|−.249%|−12.08%|
|2|2.828370|2.825250|.997157|.997752|−.950%|−44.18%|
|3|3.605386|3.600497|.995460|.997974|−1.945%|−88.30%|

Gaps are √(4+P²)−√(m²+P²), m=1.50 or 1.99. At q=0 the b=0 pole is free and the edge change is zero. At P=2 changing cutoff from 1 to 3 increases the shallow miss from 21% to 65%. Replacing b/ε by a constant leaves a 34% miss. At a=0, h=1/4 the miss remains 44%. Changing h from 1/2 to 1/8 moves the miss from 38% to 47%. An [exploratory fit](fit.log) adds z p²/ε to each **output** energy and fixes z at P=2. The shallow misses at P=1,3 are still 1.04% and 11.15%.

## Why an asymmetric split or radiation cannot lower the main edge

For P=0,1,2,3 choose v=(P/2)/√(1+P²/4), c=E(P/2)−vP/2. Over |p|≤4 in hℤ³ verify E(p)≥c+v p_z. Cubic symmetry maximizes p_z at the largest absolute component. Check each of 489 signed-permutation orbits by positive photon diagonals and a positive Schur complement at the maximum of the candidate lines, omitting the exactly saturated line on its own orbit. At that orbit use the defining root. Each free photon with energy below the candidate edge (<3.7) has |k_z|<4 on the principal zone and costs at least .95|k_z| by concavity and the endpoint value. Thus any cheaper configuration has total absolute radiated axial momentum below 4. The combined bound 8+4<2π/a−3 excludes wrapping. Since v<.9, addition gives T≥2c+vP=2E(P/2) with equality achievable. The counterfactual controls outside the main grid certify only symmetric splits. Nor is this a support proof for arbitrary continuous p.

[Off-grid code](dressed.py) extends the diagonal block to continuous momentum labels with the same virtual transfers. Arb boxes enclose cubic reflections and permutations, and two strict Schur signs validate each floating root proposal. The comparison [log](dressed.log) rounds to nearest 10⁻⁹. In [star.log](star.log) the config row gives 1/h, cutoff, inverse pitch (zero for continuum), number-counterterm flag, photon count, b and rest weight. Edge rows give P, free and dressed edges, weight, least photon denominator, speed, normalized changes and pass flags. Real outputs are lower 10⁻⁹ ticks. Independent intervals initially made one excessively fine bisection undecidable. We retain 84 rest and 60 moving steps. For boxes straddling zero use direct products for squared sines.

**Soft limit, conditional.** The finite no-photon weight has no uniform infrared interpretation. In a separate continuum coherent cloud approximation take energy denominator k(1−vμ), transverse current squared v²(1−μ²) and the same zero-pitch W normalization, μ the direction cosine. Integrating the displacement norm gives a zero-photon probability (λ/Λ)^α for a shell λ<k<Λ with

    α = q [log((1+v)/(1−v))/v−2]/(4π²).

At P=2, v=1/√2 and λ/Λ=10⁻⁶, this is .978669. [Certified constants](checks.log) and the positive exponent imply a vanishing overlap at fixed nonzero velocity under this approximation. At v=0 the leading transverse exponent vanishes. A finite-resolution detector can therefore miss a threshold. This calculation supplies the soft velocity and ignores acceleration, recoil beyond leading soft order and detector dressing. No uniform bound on discarded sectors is claimed.
