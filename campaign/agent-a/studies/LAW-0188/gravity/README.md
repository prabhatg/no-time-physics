# LAW-0188 · a fixed-count test with a genuinely entangled field

**The area normalization fails the curvature check in this finite model.** The 4D neutral entropy at the main cut grows by a factor 2.147 as the expected area doubles. On the largest histories, perturbing the spatial curvature at fixed inner and outer counts gives an entropy slope **.300 ± .248** against **1.612** from the same flat entropy per unit area. The paired difference is −1.313 ± .263 nats per unit perturbation. Reducing the perturbation by half retains a discrepancy. The temporal direction is inconclusive. Changing the cutoff also changes the inferred Newton coupling by more than a factor of six.

This calculation uses the massless real scalar in `shared.base`, without the electromagnetic connection. It is a control for the parent study. The connection, charged matter and the unprojected causal response must be judged separately.

[Protocol](protocol.md) · [local design hash](freeze.sha256) · [684 rows](samples.dat) · [scores](scores.log) · [additional checks](audit.log). The protocol and common files were hashed before scoring. The half-step, likelihood derivative and principal pair checks followed the main scores. No external registration. The stated spreads are one standard error across twelve independently seeded histories per cell. The same history drives both deformation signs. The two-standard-error gate is a diagnostic without multiplicity correction.

## State, restriction and the two cuts

The outer embedding diamond has tips at times 0 and 2. Put t equal to time relative to 1, r equal to spatial radius, and s=|t|+r. Use s<R for the inner region with R=.5 in two dimensions and .7 in four. A 4D half-size region would contain only 1/16 of the sample on average. The larger radius supplies more modes. The embedding supplies this membership and the density normalization.

For source-row retarded matrix K, set C=i(Kᵀ−K). K is half the strict order in two dimensions. In four it is the cover indicator times √(ρ/6)/(2π), ρ=N/(2π/3). The Sorkin–Johnston (SJ) covariance W is the positive part of C. Put its retained positive eigenvectors times square roots of eigenvalues into M. Thus W=MM† and the corresponding projected commutator is W−conj(W). Restrict both to the same inner sites **after** this first projection. Diagonalize the restricted commutator and apply the second projection to both forms. Taking the positive part afresh inside would prepare another pure vacuum and erase the entanglement being tested.

* In 2D follow [Sorkin and Yazdi, §3 and figure 5](https://arxiv.org/abs/1611.10281). At each cut use |λ|≥√n/(4π) with n the population at that level. Compare a rank cut keeping floor(√n) positive modes and their conjugates. At fixed region ratio the continuum log reference is (1/6) ln N plus a constant.
* In 4D retain floor(c n^(3/4)/2) positive modes and their conjugates at each step. The **total** mode budget is approximately c n^(3/4). A Cauchy slice has one fewer dimension than the diamond. At fixed aspect and microscopic scale the number of its resolution elements scales this way. This motivates the power but leaves c free. See [Surya, Nomaan X and Yazdi, equation (15) and figure 16](https://arxiv.org/abs/2008.07697) and [Belenchia et al. on double cuts in flat diamonds](https://arxiv.org/abs/1712.04227). Our convention counts both signs explicitly. We use c=1, with .5 and 1.5 as rivals. We do not transport the 2D eigenvalue threshold to the differently normalized 4D link operator.
* Eigenvalues below 10⁻¹⁰ times max(1, largest eigenvalue) count as numerical zero. A rank cut includes a tied multiplet. The `full` control removes only null directions. For a nontrivial center this gives the entropy of the symplectic modes alone. A projected-away commuting variable can carry an additional classical distribution. In every 4D uncut row the restricted W has support in the null space of the restricted commutator. No finite total entropy of that unquotiented algebra is being assigned here.

The [implementation](entropy.py) uses the retained positive eigenvectors U and eigenvalues x of the restricted commutator. Let B concatenate U x^−1/2 and its conjugate, so B† C B=J=diag(I,−I) on the projected subspace. In these coordinates the symmetric covariance is X=B† W B−J/2. Factor X=DD†. The positive eigenvalues ν of D†JD come in pairs with −ν and satisfy ν≥1/2. With z=ν−1/2 the entropy in nats is

    S = Σ [(1+z) ln(1+z) − z ln z].

The generalized eigenvalues of (B† W B,J) are 1/2±ν. Their signed sum Σλ ln|λ| agrees with the above entropy to 10⁻⁶ in all main-cut rows, including deformations. The independent eigensolve checks the sign convention. Real canonical rescaling leaves the one-pair determinant ratio invariant. [Lean](Diamond.lean) verifies this polynomial reduction and [Z3](checks.py) excludes forbidden eigenvalues between 0 and 1 under the uncertainty inequality.

### What the scores measure

Each line of [samples.dat](samples.dat) records dimension, outer N, replicate, shape label, cut, inner population, retained positive ranks, inner nullity **before** the second cut, a null-space witness, spacelike leakage, S, smallest z, and three occupation diagnostics. A modular entry −1 means untested. `witness` is the relative Frobenius norm of the component of W in the null space of C after restriction. `leak` is the Frobenius norm of the outer projected commutator on **incomparable pairs only** divided by its entire norm. This excludes timelike nonlinks as well as diagonal entries.

| Dimension and cut | S at 128 | S at 256 | S at 512 | Spacelike fraction at 512 |
|---|---:|---:|---:|---:|
| 2D threshold | 1.348 ± .044 | 1.652 ± .037 | 1.778 ± .026 | .05277 |
| 2D rank | .790 ± .025 | .925 ± .019 | 1.039 ± .015 | .08354 |
| 2D full symplectic | 7.679 ± .428 | 16.557 ± .503 | 36.599 ± .569 | 0 |
| 4D c=.5 | .695 ± .079 | 1.336 ± .067 | 1.814 ± .046 | .45815 |
| 4D c=1 | 2.529 ± .125 | 4.166 ± .167 | 5.429 ± .109 | .33290 |
| 4D c=1.5 | 5.775 ± .405 | 8.573 ± .249 | 11.651 ± .248 | .24074 |
| 4D full symplectic | 6.276 ± .497 | 17.995 ± .697 | 58.373 ± 2.143 | 0 |

The 2D endpoint slopes against ln N are .3104 for the threshold and .1791 for the rank rival, compared with 1/6. These small samples do not reproduce the asymptotic coefficient robustly. The 4D endpoint exponents for c=.5,1,1.5 are .692, .551, .506. Three populations do not establish a scaling law. The main N=512 histories retain 53 positive outer modes and on average 18.08 inner ones.

**Locality cost.** The unprojected link commutator vanishes exactly at spacelike separation. The new one has substantial weight there. A postprocessed entropy may be defined on this algebra. Promoting that algebra to the original local field would fail the spacelike-null gate. The leakage is a two-point test of the new commutator. It does not show an operational faster-than-light receiver in the original causal dynamics.

## A deformation at fixed actual count

[shape.py](shape.py) maps each history to new locations by transport of its two quantiles. It then recomputes every causal comparison, link, SJ state and restriction. Relative to the flat embedding use the 4D conformal metric g=√p times the flat metric, giving density

    b = 2(u/15 + 2v/5),     I(x)=4∫₀ˣ s³ (s−R)₊² ds
    C_out = b(1−R²)/I(1)
    p = [1+2u t²+2v r²−C_out(s−R)₊²]/(1+bR²).

This extends the LAW-0175 interior with an exterior compensation. It is one sampling prescription. Its exterior need not describe a smooth physical stress. The same discrete 4D link estimator on these conformal distributions is the model being tested. No exact curved-spacetime Klein–Gordon identity is assumed.

Under the flat distribution s has density 4s³, independent of y=r/s with density 3y², the time sign and spatial angles. The new marginal CDF is [s⁴+b s⁶−C_out I(s)]/(1+bR²). At R and 1 this equals the old CDF. At fixed s the conditional y density is proportional to

    3y² [1−C_out(s−R)₊²+2s²(u(1−y)²+v y²)].

Both CDFs have analytic polynomial integrals. Invert by bisection at the old quantiles and preserve angles and time signs. The density is positive for all four choices. Exact real algebra checks both masses. Every inner membership bit stays fixed and all paired retained inner ranks agree. Thus point counts and continuum four-volumes are both held fixed by construction. Conditioning on N alone would not establish either the metric or the spatial-volume constraint.

With the curvature convention of LAW-0175 the central linearized Einstein component is −6v and the scalar curvature is 6(u−3v) in outer-radius units. The exact fractional waist area and spatial volume are

    a = √[(1+2vR²)/(1+bR²)]
    w = 3∫₀¹ x² [(1+2vR²x²)/(1+bR²)]^(3/4) dx.

Their first variations are R²(−u/15+3v/5) and R²(−u/10+3v/10). Consequently the spatial constraint gives δa−2δw/3=2R²v/5. The fixed-four-volume version retains an extra R²(3v−u)/15. In particular u changes the area at zero central Einstein response. [Jacobson's fixed-volume result, equation (5)](https://arxiv.org/abs/1505.04753) holds the **spatial** volume fixed. The residual vanishes on the scalar-flat direction, without making the two constraints identical.

### Does the measured entropy respond like this area?

For each history use its own flat entropy S₀. Let g be the paired secant of the SJ entropy and a′ the exact geometric secant. Predict g=S₀a′ with no new slope fit. The comparison tests this specific absolute area identification. A shape-dependent finite contribution or an additive entropy offset would require a separate analysis.

| 4D, N=512 | Half-width | g ± SE | Mean S₀a′ | Paired residual ± SE |
|---|---:|---:|---:|---:|
| c=1, time u | .36 | −.129 ± .088 | −.177 | +.049 ± .088 |
| c=1, radius v | .18 | .300 ± .248 | 1.612 | −1.313 ± .263 |
| c=.5, radius v | .18 | −.195 ± .120 | .539 | −.734 ± .128 |
| c=1.5, radius v | .18 | .896 ± .354 | 3.460 | −2.564 ± .372 |
| c=1, time u | .18 | −.321 ± .198 | −.177 | −.144 ± .197 |
| c=1, radius v | .09 | .541 ± .365 | 1.600 | −1.059 ± .358 |

At N=256 the main v residual is −1.091 ± .164. At 128 it is −.475 ± .251. The response estimate η=g/(A a′) at N=512 is .01049 ± .00866 from v and .04091 ± .02783 from u. The v estimate does not even exclude zero by this two-error screen, so inverting it to report a precision G would be unsound.

A finite history has discrete order changes. Taking its pointwise derivative between changes would give the wrong ensemble answer. The [additional check](audit.py) uses the independent identity for the derivative of the expectation at zero, Cov(S₀, Σ_i ∂ ln p_i), under the undeformed law. The sample covariance across the same twelve N=512 histories gives +.743 ± .696 for u and −1.827 ± 1.597 for v, with delete-one jackknife errors. These likelihood estimates are noisy. The finite secants fail the stated gate, without settling an infinitesimal high-density theorem.

## Matter first law and the equilibrium residual

Vary the leading retained **outer** SJ oscillator's occupation on the flat background. For a Gaussian mixture with mean occupation ε, the restricted covariance gains ε FF† in the B basis, where the columns of F are B† times the leading column of M and its conjugate, restricted to the region. The commutator and projections remain fixed. This is a physical state change in the retained oscillator algebra.

For normalized positive eigenvectors h of D†JD, perturbation of the similar matrix XJ yields ν′=ν‖h†D⁻¹F‖². Each mode contributes β_mod ν′ with β_mod=ln(1+1/z). This is the occupation form of the Gaussian modular first law. The calculation requires strictly positive z. Every flat main row meets the 10⁻¹⁰ screen. At N=512 the predicted nats per unit occupation are 2.95717 ± .06040 in 2D and 2.44929 ± .06459 in 4D. Recomputing entropy with a positive 10⁻⁷ step gives maximum deviations 7.39×10⁻⁶ and 9.6×10⁻⁷ respectively. A 10⁻⁵ check is also logged.

Two checks separate a state change from the gravitational assumption.

* A unit of occupation increase per unit **negative** v is an independent trial. Its modular change plus the measured geometric change is +2.149 ± .230, inconsistent with stationarity for this choice. The occupation rate is an input. The field equation has not selected it.
* For comparison impose the LAW-0175 conformal-ball modular response with K_ball=4πR⁴/15 and δT₀₀=M² δG₀₀. With the flat area normalization this calls for a matter slope −(2R²/5)S₀ per v and zero per u. At N=512 it would take .440 ± .020 occupation units per unit negative v to supply that positive cost on the negative-v branch. This is a required rate calculated from the response. Inserting the stipulated matter law into g gives the raw v balance −.764 ± .257. Also subtracting (2/3)S₀ w′ to enforce the spatial Lagrange correction gives −1.300 ± .263. For u the corrected residual is +.049 ± .088. The exact finite secants and the linear Einstein comparison differ slightly.

The shape and state derivatives are separate perturbations about the same flat histories. The first law does not identify this oscillator's modular generator with a local energy density on all boosted balls. Neither a measured conserved stress nor self-consistent gravitational backreaction is supplied. There is no extra area term added to S₀ on top of interpreting that same entropy as the area term.

## Newton normalization and the species test

Let ℓ=ρ^−1/4 be the nominal 4D spacing. In units of ℓ² the flat waist area is A=4πR²√(N/(2π/3)). If η=S/A were the full horizon coefficient, G/ℓ²=1/(4η) and M²ℓ²=η/(2π) in natural units. Only dimensionless ratios follow. The table uses the ratio of the mean entropy to the same fixed area.

| N=512, one real scalar | η | G/ℓ² | M²ℓ² | Projected nats per planar molecule |
|---|---:|---:|---:|---:|
| c=.5 | .018842 | 13.2681 | .002999 | .10879 |
| c=1 | .056389 | 4.4335 | .008975 | .32556 |
| c=1.5 | .121014 | 2.0659 | .019260 | .69868 |

The cutoff sensitivity exceeds the prospective 10% gate. Even at c=1, η runs .05253, .06119, .05639 over the three sizes. For independent copies at the same per-species resolution, S and η multiply by the species count j. At c=1, j=2 and 10 give G/ℓ²=2.21675 and .44335. The separate LAW-0173 minimal real-scalar proper-time benchmark gives M²ℓ²=j/(24π) if its regulator length is identified with ℓ. The inferred G divided by that benchmark is 1.478 for every j at c=1, ranging from 4.423 to .689 over the cuts. Species replication cannot cure this ratio. Different nonminimal couplings or a different relation between regulator lengths change the comparison. There is no matching induced-curvature calculation with this same SJ regulator.

### Exactly where LAW-0172 applies

For a single scalar with the unprojected integer link commutator after removing its common factor, the LAW-0172 ceiling is B[1+ln(√(N−1)/2)] nats on a nondegenerate **principal subsystem of endpoints of B horizon molecules**. Its Hubble-scale ceiling 24.934 and required 36.276 per molecule remain the earlier conditional result. Neither number is the finite bound at N=512. The finite per-molecule factors here are 2.72895, 3.07748, 3.42504. For one canonical pair with covariance X and commutator magnitude q the symplectic eigenvalue is √det(X)/q. The integer lower bound on a nonzero q matters.

The [audit](audit.log) checks all unprojected 4D links in the twelve N=512 orders as individual endpoint pairs. The largest pair entropy is 2.36814. They test the pair inequality without identifying a horizon. After the first projection even originally spacelike pairs can acquire a small commutator. Among such pairs with resolvable projected commutator, 67.7–71.2% exceed the old numerical factor. They never met the original link hypothesis. No projected original link exceeded the factor in this check. The final doubly cut variables are linear combinations, with neither the principal integer determinant nor an actual count B. The table's last column divides η by the assumed planar density √3/10. It is an illustrative conversion only. It cannot be used to evade or re-prove the earlier ceiling.

## Emergence and replay

**Time.** Relations orient the retarded kernel. External tips and a fixed duration set the ensemble. The SJ spectral projection uses the entire history and gives no autonomous prescription for preparing a clock at an earlier event.

**Distance.** The inner cut, shape transport, density-to-spacing identification and geometric comparison see the embedding. Inferring entropy from an order with a supplied marked region does not derive the spatial constraint or the absolute length unit. A fundamental metric yielding the same records remains allowed.

Use `bash gravity/replay.sh` from LAW-0188 with Lean 4.19 and the parent Python requirements. The script checks the design hash, verifies the algebra, regenerates all samples and recomputes the follow-ups. Numerical comparison allows 3×10⁻⁶ absolute or 2×10⁻⁷ relative variation with exact sample labels and ranks. Lean verifies eight integer identities with denominators cleared. Z3 tests fifteen real polynomial implications and controls, including transported masses and density positivity. The SJ spectrum, quadrature and statistical errors are numerical. Earlier failed gates remain in force. Manuscript on hold.
