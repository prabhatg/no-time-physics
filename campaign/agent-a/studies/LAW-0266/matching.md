# Which part of the vacuum function can a charged spectrum determine?

[Lean](Trace.lean) · [Z3](tests.py) · [Arb](endpoint.log) · [Cold Hessian](cold/README.md) · [Frame challenge](frame/README.md) · [Spectral thresholds](spectra/README.md)

## The zero of energy is part of the model

Take the [inherited action](../LAW-0262/README.md) at the level of the local effective potential. Use GeV units, canonical Φ=X+iY, f²=M m_p, M=2.435×10¹⁸, m_p=.938272, z=|Φ|²/f², β=1/√6, A=exp(βY/M). Let U be an Einstein radial term, W the matter vacuum at its relaxed Higgs minimum and χ the cold topological susceptibility. Include chiral and angular terms separately. Evaluate the smooth transverse source at zero, excluding any non-differentiable chiral force. A regular z dependence has no first derivative with respect to Y there. Thus

    V = U(z) + A⁴W(z) + V_QCD,
    S_Y = −(4β/M)W(0) = −(4β/M)[J + W(0)−W(1)],    J=W(1).

For H₀²=G⁴/(3M²), G=1555848.307 and S_Y=3H₀² × .002030978105 GeV the target is W(0)=−E=−2992.89111 GeV⁴. The inherited |θ|≤10⁻¹⁰ prior requires |J|≲3.21×10⁻⁶ GeV⁴ before mixing, a factor 9.32×10⁸ smaller. Changing a constant in W while compensating U changes the force. Matching just the late total cosmological constant fixes neither. The late small total is an additional tuning. A fitted difference with J unspecified does not suffice.

**Scale test.** If every matter scale tracks Φ, and W=z²F(ln z) tends to zero at zero with no independent additive term, S_Y vanishes. Finite powers of the logarithm satisfy this condition. This statement concerns the smooth trace source. Classical scale invariance alone does not prohibit dimensional transmutation or an independent finite gravitational coupling. In the portal model the fixed broken Higgs scale μ_H²=m_h²/2, v, and κ supply a surviving origin energy after the cold subtraction. Removing that independent scale removes this explanation. A different sector with a surviving scale could replace it.

Other inputs include the QCD scale, quark masses, condensates and χ, the cold matter offset, bare Q, D₂ and N in the split controls, bare L in one, and the higher powers of Φ/f or a mediator scale in the other two. D₁ retains an imposed tiny Yukawa. Seven linear flavors remove those explicit vectorlike offsets. They retain the Higgs and strong inputs, the selected Yukawas, f and any finite local terms. The mixed U example brings back two bare scales. The subtraction scale labels matching conventions. H, a temperature, a state or a cutoff can introduce scales, and none is a prediction of this scale-free test. The radial potential has its own scales even when W vanishes.

## A subtraction-independent obstruction in a restricted EFT

Define 2I=2[W(0)−W(1)]+W′(0)+W′(1), primes in z. A constant, z, z², and hence the whole broken-branch tree Higgs energy drop out. For z²F(ln z) with zero value and first derivative at zero, 2I=F′(0). For example the single logarithm survives while a pure squared logarithm expanded at the cold point does not. Running coefficients need consistent matching. This functional is not invariant to z³, new fields or arbitrary changes of operator content.

For Dirac fields with squared masses mᵢ²z use the [one-loop convention](https://arxiv.org/abs/hep-ph/0111209) in the matter frame with fixed subtraction scale. The nonpolynomial part is −C z² ln z, C=Σ dᵢmᵢ⁴/(16π²) with dᵢ the internal gauge dimension. Thus 2I=−C. This is a local zero-momentum calculation. Curvature, derivative corrections, matching across a nonadiabatic passage and higher loops are outside this identity.

**Analytical extension to noncommuting matrices.** Let F(z)=A₀+zB₀ be a finite Hermitian squared-mass matrix with A₀,B₀ positive semidefinite and F(1)≥m²1 for m>0. Let k=dim ker A₀. For one block with common multiplicity d, two integrations by parts and three derivatives of the Euclidean log determinant give

    2I = ∫₀¹ z(1−z) W‴(z) dz,
    W‴(z) = −4d/(16π²) ∫₀^∞ t tr[(R¹ᐟ² B₀ R¹ᐟ²)³] dt,    R=(t1+F(z))⁻¹.

Indeed the Dirac integral is −2d∫t tr ln(t1+F)dt/(16π²) up to subtractions. The third derivative is convergent for z>0. The endpoint terms are safe since F(z)≥zm²1 and the bound with ||B₀||³ gives at most a 1/z singularity in the third derivative. For unit v in ker A₀ the Rayleigh quotient on R⁻¹ᐟ²v equals b/(t+zb) with b=v†B₀v≥m². By min-max at least k eigenvalues reach m²/(t+zm²), the others are nonnegative. The integral of t/(t+zm²)³ is 1/(2zm²). Hence

    2I ≤ −k d m⁴/(16π²).

The sign excludes a cancellation among such fermions. The Lean proof checks the quotient, cubing, trace sum and endpoint algebra. Differentiation, integration and the min-max step above are analytical. The hypothesis is on squared masses. Affine mass matrices themselves need not satisfy it.

## How the invariant reaches gravity

Hold the cold radial minimum and diagonal mass mσ=9059.32 GeV by a separate radial adjustment. For J=0, U′(1)+W′(1)=0. At θ=0 the other diagonal mass is m₀=√χ/f, χ=(.0755 GeV)⁴. The off-diagonal element is 8βW′(1)/(Mf). A positive block requires |W′(1)|<P=mσm₀Mf/(8β)=3.85012×10¹⁹ GeV⁴. With the individual origin matter budget |W′(0)|≤R=.052662 H₀²f²/2=19817.32 GeV⁴,

    |W′(1)+C| ≤ R+2.01 E + 2|J|.

Thus the radial adjustment cannot in general repair the cold mixing. The inherited 45/300/45 TeV linear masses require |W′(1)|/P≈8.004. A separate cancellation against U at zero would cost at least 2.3885×10¹⁴ as an additive dimensionless b shift. This bound is on the size of the extra b term, not its reciprocal precision. The individual budget is an assumption, not a consequence of slow roll for the sum. At 100/100/30 TeV the ratio is .149628. The light range is approximately 52.32466/√(1−(W′(1)/P)²) μm. The nominal inherited force screen gives C≤9.60717×10¹⁸ up to the small endpoint allowance. See [exact local diagonalization](cold/README.md) and [threshold optimization](frontier/README.md). Holding the unmixed radial mass fixed is also an input.

## Same masses and anomaly, different answer

Take D=50, Q=30, U₁=50, U₂=550 TeV. The [running and proton benchmark](endpoint.log) gives gap .001333 and 5.90×10³⁵ yr at the assumed vector matching. Linear masses give C=1.739×10²¹ and a saddle. Replace just the two U masses by a Hermitian matrix with diagonal entries M₀±K√(1−p) and conjugate off-diagonals K√p Φ/f and its complex conjugate, M₀=300, K=250 TeV. Opposite flavor charges allow those entries and bare diagonal terms. The determinant stays positive and phase independent for 0≤z≤1. This preserves zero net U winding and both cold masses. Threshold running here neglects Yukawa feedback and any new flavor dependence of the proton current.

For t=(K/M₀)√(1−p+pz) the masses are M₀(1±t). Scale-dependent traces are quadratic. The even powers t⁶ and above in −2Σ(1±t)⁴ ln(1±t) have positive coefficients, since the fifth derivative of (1+t)⁴ ln(1+t) is 24/(1+t). The series converges uniformly through the needed derivatives. For each (1−p+pz)ⁿ with n≥3 the derivative of 2I in p is n[1−(1−p)ⁿ⁻¹−(n−1)p(1−p)ⁿ⁻²], positive for p>0 by binomial expansion. The pair contribution increases from zero to 8.24025×10¹⁸. Arb brackets the unique cancellation of the other 1.80288×10¹⁷ at p≈.265301411. The printed digits alone are insufficient to reproduce exact cancellation. The script retains the enclosure.

If both slopes are held fixed, .5% force agreement permits a total p width only 3.005×10⁻¹⁷. If the matter polynomial can refit the force and origin curvature and the cold slope need only pass the nominal range cut, the entire p interval is allowed by this particular cut. These are different questions. At the cancellation the origin U masses are 85.714 and 514.286 TeV. The cold derivative ∂ln det/∂ln r is −1.206 versus +2, testable in a radial gluon amplitude. The inherited step estimate changes to Λ₅≈.820 MeV with condensate slope about 30.93 times the target. This is a counterexample to a mass-only inference, not a working inflationary solution.
