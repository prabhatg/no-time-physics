# Distinct source and detector couplings can mimic the paired shear

[Plan](plan.md) · [Follow-up](split.md) · [Computations](vertex.py) · [Scores](vertex.log) · [Lean](Split.lean) · [Axioms](Split.log) · [Replay](replay.sh)

**A positive matrix of propagators can reproduce all three fitted numbers through its cross response.** This requires different couplings at the two ends. A new consequence is independent of the fit. With common massless gravity and the positive spectral assumptions below, at least one same-species propagator must exceed the cross propagator by more than 1% at one of the three measured momenta. The explicit two-pole alternative fails both extra momentum tests.

## Quadratic physical model

Use squared Euclidean momentum Q in the [LAW-0226 shear units](../../LAW-0226/shear/README.md). Two conserved traceless external stresses J₁,J₂ couple to a universal massless tensor and two positive free massive spin-two fields. In physical transverse polarizations each mode has kinetic term (Q+s)h²/2 and source h(v₁J₁+v₂J₂)/√B. This gives the transverse exchange of a free Fierz–Pauli field on conserved traceless sources, avoiding a longitudinal response and the difference of massive and massless trace projectors. This construction does not specify nonlinear constraints or interactions. Choose B=8 log(2)/3 and coupling vectors

    (1,1),    √(−c₁) (1,−1),    √c₂ (1,1),      c₁<0<c₂.

The residue matrices are positive semidefinite outer products. There are no negative kinetic energies or negative squared masses. The free massive retarded Green functions have support inside or on the light cone. A negative cross residue is an opposite sign of the two vertices. Each diagonal propagator is positive spectral. In the mixed experiment the source acts on species 1 and the detector on species 2, giving

    B D₁₂(Q) = 1/Q + c₁/(Q+s₁) + c₂/(Q+s₂).

Writing F(Q)=1/[BQ D₁₂(Q)] defines an **apparent** normalized stiffness. This is the reciprocal of one matrix element. The original diagonal proof uses reciprocal diagonal response and still applies to D₁₁ and D₂₂. In particular, the mixed fit cannot serve as the autocorrelation of a single universal stress.

For t>u>0 set F=1−aQ/(Q+t)+bQ/(Q+u). Define p(k)=F(4k²)−4F(k²)+3. The first two p values are linear in a and b with rows [f(t),−f(u)] and [f(t)r(t),−f(u)r(u)], where f(s)=3/[(s+1)(4s+1)] and r(s)=(s+1)/(16s+1). The determinant is nonzero for distinct scales. The scales themselves are chosen, so two readings cannot identify them along with both amplitudes.

The fitted numerator is KQ²+H Q+tu with K=1−a+b, H=t+u−au+bt. For a,b,K>0 its signs at 0,−u,−t and large negative Q imply roots −sᵢ with 0<s₁<u<t<s₂. Partial fractions fix the displayed residues. All accepted tests have −1<c₁<0. Thus the negative Yukawa term cannot reverse the massless static sign even at short distance. For a transverse logarithmic response the radial force factor is 1+Σ cᵢ mᵢr K₁(mᵢr), with mᵢ=√sᵢ. The identity (z K₁)'=−z K₀ and the limit at zero bound z K₁ by one, giving the same sign control. The tested sources are traceless. Static traceful phenomenology needs its own tensor factors.

## Predicted discrimination

The initial t=.5,u=.1 fit uses a=.925005624 and b=.088676846. It gives s₁=.093181584, s₂=3.278442662, c₁=−.057100075, c₂=5.166909653. All numbers come from model inputs. Direct Acb quadrature evaluates the original five-mass reference by integrating the subtracted kernel (m²+z) log(1+z/m²)−z with z=Qv(1−v) and the scalar and Dirac weights on [0,1], including the high momentum outside the previous low-Q series convergence range.

| k | Reference | Cross response | Same species |
|---:|---:|---:|---:|
| .5 | .44392331 | .44392331 | .60095593 |
| .25 | .02969309 | .02969309 | .13762473 |
| .125, held out | .00189014 | −.00448346 | .01987987 |
| 1, held out | 5.73274700 | 1.40850718 | 1.48672075 |

Of 15 scale pairs, eight passed the cross calibration and sign tests. Seven had K<0. All eight survivors gave a negative p(.125) and failed p(1) by more than 1%. The k=1 probe extrapolates to Q=4. For the initial fit the auto propagator exceeds the cross value by 4.847%, 6.281% and 4.270% at Q=1,1/4,1/16. The low-k sign reversal is a test of this family, not of all cross models.

## Why there must be a detectable split

**Analytical reduction and Lean certificate.** Let D be any real symmetric unsubtracted positive spectral matrix with common massless residue 1/B in each element. Require positive D₁₂ at Q=1,1/4,1/16. Write C=BQ D₁₂ and M=BQ(D₁₁+D₂₂)/2. Then M≥1 and M−C≥0 increases with Q. Indeed, M−C is half the antisymmetric-source response, a nonnegative mixture of Q/(Q+s). If neither diagonal exceeds 1.01 times D₁₂, then M≤1.01 C. Let X=1/C and δ=X−1/M. Consequently

    X≤1.01,    0≤δ≤.01 X,    δ≤(M−C)X²≤1.01δ.

Use x,a,b here for X in descending Q order and c,d,e for the corresponding δ. Monotonicity gives e a²≤1.01 d b². The diagonal average is positive spectral, so the [previous tangent inequality](../../LAW-0226/shear/Spectral.lean) gives

    1421[(x−c)−4(a−d)+3]−180 ≤ 7436[(a−d)−4(b−e)+3].

But the two 1% gates require x−4a+3≥.439 and a−4b+3≤.030. The inequalities contradict each other. In [Split.lean](Split.lean), gap combines the monotonicity bounds, floor uses (a−.7b)²≥0 to bound 29744e−13120d, and incompat closes the linear comparison. Five Z3 checks cover the corresponding scalar reductions. No tensor quantization or analytic continuation is proved by Lean.

This statement compares exact means. A measurement needs gain calibration across species. For a concrete statistical model take n independent signed log-ratio readings per diagonal and momentum with independent Gaussian error of known standard deviation σ in each log ratio. Fisher information is n/σ² per log ratio. A simultaneous one-sided 95% upper margin is σ√[2 log(6/.05)/n] by a Gaussian tail and a union bound, which needs no independence across the six contrasts. Upper bounds all below log(1.01) reject the model conditional on the two paired gates. Unknown port gains can mask the difference. The synthetic calculations themselves have no random draws.

## Beam, electrical and thermal limits

In two transverse dimensions the extra potentials are cᵢ K₀(√sᵢ r) in units of the massless logarithm. Uniform disk smoothing of radius d bounds their absolute sum by 2Σ|cᵢ|/(sᵢ d²), using radial rearrangement and ∫₀^∞r K₀(mr)dr=1/m². With d≥10⁴ Planck lengths, one Planck length √(2π/B) inverse cutoff units under the prior Einstein convention, the initial mixed fit adds at most 1.288×10⁻⁸ in log units. The [preceding Duhamel argument](../../LAW-0226/shear/README.md) gives a relative signal error below 7.79×10⁻⁸ at χ=π/3, R≥2, relative to .5. This only bounds the specified transverse exchange. No control of nonlinear support stresses or derivatives is inferred.

The two massive modes are neutral. Their tree-level vertices supply no missing Abelian or strong kinetic term. The earlier charged-fermion inverse fine structure contribution 5.37438 remains a partial prediction under its own assumptions. The previous charged-current and thermal inference of a single shear cannot be transferred unchanged to these new vertices. If populated as two free massive spin-two species with five polarizations each, their ideal pressure at T=1/8 is .918854 photon pressures in the initial fit. The numerical Bose integrals use infinite and truncated momentum ranges. This estimate assumes an equilibrium bath and includes the pole above the unit cutoff. A completion valid only below cutoff cannot claim this thermal extrapolation. Their creation history, self-gravity, loop corrections to B and energy budget are undetermined.

The common massless coupling is supplied. The earlier nine-vector induction obstruction survives if the unmodified determinants are required to generate this action. The mixed response instead supplies distinct effective sources and an independent kinetic calibration. Both durations and distances use background frequency, temperature and metric. A fundamental metric remains allowed.
