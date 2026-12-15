# LAW-0171 · Mathematical challenge to the local count

**VERIFIED scope.** Independent calculation within Agent A, given B's note and the question, with no shared numerical code. See the [frozen design](protocol.md), [log](replay.log) and `bash replay.sh` (C++17, Python, NumPy, SymPy, Z3). The finite-age covariance is exploratory. We supply the spacetime, intensity, horizon and cut labels, orientation, and units with ℏ and light speed set to one. No time sequence, thermal bath, spin reference or clock is in the records.

## Which count?

**VERIFIED.** Use the spacelike-cut [Barton et al.](https://arxiv.org/abs/1909.08620) one-molecule. Unrestricted links across a plane are unsafe because arbitrarily boosted near-null pairs can contribute. Work in flat four-dimensional spacetime in units of ℓ = ρ^(−1/4). Use positive past depth t to the cut. A base (t,x,transverse) with −t < x < t must have exactly one future point before the cut, and that point must satisfy x′ < −s at depth s. The full cone has volume V = πt⁴/3. Integrating a spherical cap of radius t−s and height t−x−2s up to s=(t−x)/2 gives allowed volume a = π(t−x)³(5t+3x)/48. The Poisson probability is a exp(−V). Integrating over x,t gives m = √3/10 per transverse area ℓ². This measures area with supplied labels.

**VERIFIED.** At physical age T and base area A with full future cones inside the sampled volume, write z = πρT⁴/3, P = erf(√z) − 2√(z/π) exp(−z). For local count N and total volume count B in that finite fixed region,

    E N = m A √ρ P
    Cov(B,N) = ρ ∂ρ E N = m A √ρ [P/2 + 2 z^(3/2) exp(−z)/√π].

Differentiate the Poisson weight at fixed event locations, whose log derivative in log ρ is B−E B. The local mean retains 44.7% at T=ℓ and 99.999975% at T=2ℓ. Covariance per mean tends to 1/2. This result concerns counts, irrespective of which function of B is used to label the history. It does not turn that label into a dynamical source.

## Pair test

**REFUTED.** Independent Poisson thinning into successful bases fails. Causally related bases cannot both qualify because the later base is on the wrong side. For unrelated bases use V₁,V₂ and allowed volumes a,b. Let I be the full overlap and J its allowed part. Given both bases, the joint probability is

    p₂ = exp(−V₁−V₂+I) [(a−J)(b−J) + J].

**VERIFIED.** The first term counts two exclusive tips and the second one shared tip. The connected term vanishes outside overlapping cones. Its absolute integral is finite by polynomial phase space times exp(−max Vᵢ). Thus for a growing square window the limiting variance per area in ℓ units is m plus the integral of p₂−ab exp(−V₁−V₂) over both depths and x coordinates and the relative transverse plane. Boundary fractions vanish by dominated convergence.

**CONDITIONAL numerical check.** In [fano.cpp](fano.cpp) order the depths t,ht, set x₁=t x, x₂=t y, spatial separation t d. The doubled measure is 4π t⁵ d dt dh dx dy dd with |x|<1, |y|<h, |x−y|<d<1+h. Scale all volumes by t⁴ and integrate t analytically, producing Γ(7/2) for the two-tip terms and Γ(5/2) for the shared tip after the factor 4 cancels. Set p₂=0 for d<1−h. Integrate the sphere lens for I exactly and transverse disk lenses for J by Gauss quadrature, clipping J to its geometric bounds. Orders 8,12,16,20 yield F = Var N/E N of 1.17096, 1.17101, 1.17101, 1.17102. These are convergence checks without a certified remainder. The variance coefficient mF ≈ 0.202826 agrees to 0.00001 with a [separate preprint](https://evidencepress.org/releases/horizon-molecules-single-sprinkling/) located after computation.

**CONDITIONAL.** With ℓ²=8πG, imposing S=cN and E S=A/(4G) in the deep limit forces c=20π/√3 nats. Then Var S/E S≈42.48. Area inversion has RMS uncertainty 2.6002 ℓ√A. For A proportional to L² the linearized fractional length variance is 1.6902 ℓ²/A. B's alternative map, if its square root acts on Var S/E S, would raise its length variance by √F≈1.0821. Neither rule specifies fluctuations in physical length or their time spectrum. In particular a snapshot F is insufficient for the variance of a difference of snapshots.

## Entropy, gravity and the clock

**CONDITIONAL.** Supply [Jacobson's equilibrium hypotheses](https://arxiv.org/abs/gr-qc/9504004) on every local Rindler horizon. With vanishing shear and expansion at the reference section, linearized focusing gives δA=−∫λRₖₖ dλ dA. Boost heat is −κ∫λTₖₖ dλ dA and Unruh temperature κ/(2π). Clausius with entropy density η=cm/ℓ² gives Rₖₖ=(2π/η)Tₖₖ. For every null k this determines the tensor up to a metric multiple. Conservation and Bianchi give Einstein gravity with a constant Λ. Matching G fixed c. The count does not establish the Clausius law or [fixed-volume entanglement equilibrium](https://arxiv.org/abs/1505.04753).

**REFUTED.** Count statistics determine no unique nontrivial modular clock. The abelian count algebra has trivial modular flow. Even an ideal Poisson count with one microstate per n has successive probability ratios μ/(n+1), incompatible with a constant exp(−c) at n=0,1 for μ>0. A stronger rival keeps the count distribution and the entire modular spectrum. In each occupied block take a faithful spin state R=diag(1,3)/4 or HRH with H the Hadamard matrix. The fixed laboratory Z commutes with R and fails to commute with HRH. Its modular evolution under conjugation by the state's imaginary powers is constant in one and rotates through angle s ln 3 in the other. A separate spin axis and a way to implement that evolution would distinguish them. Neither is supplied by the count. The two examples compare at equal entropy and can share arbitrary spectator degeneracies. Z3 checks the probability and ratio exclusions. SymPy checks the cap, overlap, derivative and matrix witness.

**UNRESOLVED.** In the [vacuum conformal ball](https://arxiv.org/abs/1102.0440), the geometric modular generator weights the energy density by 2π(L²−r²)/(2L). At the center dt/ds=π(L²−t²)/L gives t=L tanh(πs) up to orientation. Extending that special result to a finite-age rolling state requires its algebra, state and a detector response. The crucial test is a predicted unequal-cut covariance transferred to two independently read arms at fixed geometry. The area statistic alone supplies neither a dynamical clock nor an arm spectrum.

## Exploratory unequal-cut bound

**VERIFIED.** In the same planar model translate the cut parallel to itself along the horizon generator by coordinate time τ in ℓ units. Keep the transverse window fixed with dimensionless area W=A/ℓ². Any base of depth <τ at the second cut is decided entirely by points after the first cut. That part of the count is independent of the first record. Only the depth ≥τ tail contributes to their covariance. For this tail at one cut,

    Var(N_tail)/W ≤ B(τ)
    B = m Γ(3/2,z)/Γ(3/2) + 4π(π/3)^(−3/2) [Γ(7/2,z)+Γ(5/2,z)],
    z = πτ⁴/3.

Here Γ(s,z) is the upper incomplete gamma. To prove it, order the depths t≥u≥τ and put V=πt⁴/3. The positive part of the connected kernel is bounded by exp(−V)(V²+V) on a transverse disk of radius t+u and zero outside. The measure after integrating both x coordinates, the disk and u, including the ordering factor, is at most 16π t⁵ dt. Integration gives the stated bound, also for finite earlier starts.

**VERIFIED.** Cauchy gives |Cov|/W ≤ √[B(0)B(τ)]. For z≥84.8 use Γ(1+p,z) ≤ exp(−z) z^p/(1−p/z) by log concavity of the power. [check.py](check.py) uses the lower Taylor sum for exp(84.8), together with 3.14159<π<22/7, to give B(0)<57 and **|Cov|/W < 3×10⁻¹⁵ at τ≥3**. Each gamma bound decreases at least as fast as exp[−2(τ−3)] thereafter since (1−p/z) dz/dτ>2. This bound assumes a supplied inertial slicing.

**CONDITIONAL.** In the stationary infinite-past limit the one-sided count spectrum is 4 times the cosine transform of the covariance at positive cyclic frequency. Its infrared behavior is a finite constant plus O(f²), with the constant possibly zero. The absolute integral bound gives S_N ≤ 685 W times the light travel time across ℓ. A linearized area readout h=δN/(2mW) therefore has S_h ≤ 685/(4m²W) times that travel time. This controls a mathematical estimator. It supplies no physical transfer to a moving mirror. An entropy spectrum with power persisting over arm light times needs a different kernel or response.

**CONDITIONAL.** At ℓ=8.10×10⁻³⁵ m and W=(4 km/ℓ)² this gives an estimator amplitude spectral density below 8×10⁻⁵⁸ Hz^(−1/2). The supplied area and physical slicing are essential. No gravitational-wave detector exclusion follows from this bound.
