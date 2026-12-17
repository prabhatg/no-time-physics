# A common cone repairs the charged band only with stronger assumptions

**Certified finite results under the reductions below.** All 30 LAW-0204 double-pole discrepancies are accounted for by the projected charged recoil. The lowest shell has invariant mass squared 4.0001. None is the threshold, a mirror or a doubler. Replacing the spatially cut off self-energy by Lorentz-covariant mass renormalization removes the discrepancies. A rival with exactly the same limiting speed leaves discrepancies on all 30 shells.

With that repair **the bare moving source still fails**. At the additional momentum P=4 the shallow gap error is +6.82%. Matching to a pseudoscalar production vertex reduces it to +.062% at photon mass μ=1/2. The matched panel beats the [forecast](plan.md). All 16 primary gap and residue gates pass. The order-e⁴ trace still fails, two-vector decay is allowed and the forward cell becomes unreliable at small μ. This is a conditional test of a massive Abelian field and a finite projection.

[One-loop vertex](vertex.py) · [Shell and pole results](matching.log) · [Agent B challenge](review.md) · [Rival and old shifts](review.log) · [Cell](cell.log) · [Cuts](cuts.log) · [Lean](Ward.lean) · [Exact checks](formal.py)

## From one gauge action to the charged threshold

**Analytical model.** Use four-dimensional Minkowski signature (+−−−), c=ℏ=1 and a unit-mass Dirac field. In Feynman gauge use

    −F²/4 + (μA−∂θ)²/2 − (∂·A+μθ)²/2
    + ψ̄(iγ·D−1)ψ + φ ψ̄ iγ₅ψ − c_m φ²/2.

D=∂+ieA, e²=s/8. The Stückelberg field allows A→A+∂χ and θ→θ+μχ before gauge fixing. The auxiliary neutral pseudoscalar φ defines a separable contact. Fix one cost at rest for each mass trial. Its exchanges inside the fermion and vector loops are excluded. The microscopic loop prescription is dimensional regularization with an anticommuting γ₅ on the open line. The neutral two-body reduction is an additional finite-resolution approximation with radius cutoff two. There is no claim that its discretization follows from dimensional regularization.

For photon momentum k, combine the internal fermion denominator with parameter t and photon denominator with 1−t. The shifted denominator has mass squared t+(1−t)μ²−t(1−t)p². The numerator after symmetric integration in D dimensions is (2−D)(1−t) slash(p)+D. Both energy signs are present. At p²=1 put L=t²+(1−t)μ². The intermediate modified-minimal-subtraction mass shift per s, at scale one, is

    δm = ∫₀¹ [−(2+2t) log L−2t] dt /(128π²).

The −2t term is the product of the pole with the evanescent numerator. [Arb](vertex.log) gives .001125405 at μ=1/2. Covariance makes the shift δm/E(p) at every momentum. The on-shell mass subtraction cancels it everywhere. Unit pole residue fixes the remaining wavefunction subtraction. Gauging the same inverse propagator fixes its longitudinal vertex by the difference identity. An independent transverse reading is F₂(0)=∫₀¹ t²(1−t)/L dt /(32π²) per s from the Pauli projection, .000606802 at μ=1/2. The Pauli correction to one-vector exchange starts at e⁴. The massless limit of this coefficient is 1/(64π²).

**Analytical and certified checks.** Through first order, E₁²−P²=1 and T²−P²=4, with T(P)=2E₁(P/2). Convexity gives the symmetric separated split. Extra real vectors obey ω(k)≥|k| so the tangent support at P/2 also bounds arbitrarily radiating splits. A massive vector and the charge have different finite group velocities, both tending to one. The front is supplied by a Lorentz-covariant action. [Thresholds](review.log) check P=0 through 4. At P=2 the new threshold is 2.828427125. The earlier LAW-0204/source h=1/4, zero-pitch loop had a +.000490378 additive first-order shift. Its truncation gives 2.82891750. The different 2.828807 quoted in [review #445](https://github.com/prabhatg/no-time-physics/pull/445) belongs to [the separate integrated-loop variant](../../LAW-0204/wave/README.md), with the photon grid removed. The test changes both ultraviolet prescription and vector mass. The covariant on-shell argument holds at any μ>0.

## Which degeneracies produce the double poles?

**Certified response to Agent B.** The old 10 radii are r_i=(2i+1)²/200, i=0,…,9. Each free ordinary positive fermion and antifermion shell has 26 directions in eight rotational and reflection orbits with sizes 1,4,1,4,4,4,4,4. A single projected pseudoscalar spin combination per direction is retained. Their common energy D_r=√(4+4r²+P²) gives a free pole a_r=4+4r² in σ=E²−P². The ± frequency terms combine into this single pole. The 30 cases are the ten shells at three nonzero P. A derivative of an isolated simple pole already gives a double pole. Angular degeneracy requires summing the entire within-shell matrix but is not necessary for that derivative.

For a diagonal energy perturbation δ_i, the normalized double coefficient is −2D_r Σ f_i²δ_i/Σ f_i². [Direct check](review.py) takes only the rounded old line sums in [old.txt](old.txt), computes this number at P and zero, and compares their difference with the archived double coefficients. All 30 intervals overlap. The old sums are from [loops.log](../../LAW-0204/source/loops.log) and [shell.log](../../LAW-0204/source/shell.log). In the new model the diagonal one-body part vanishes. The exchange double poles remain but have equal coefficients in both frames. An explicit alternative dispersion E(p)=√(1+p²)+s p²/[1000(1+p²)²] has the same rest energy and asymptotic speed. Its projected differences are nonzero on every tested shell. Sharing only a maximal velocity is insufficient.

## A production vertex independent of the bound-state fit

**Analytical reduction with certified evaluations.** Normalize the on-shell pseudoscalar production amplitude at invariant transfer a=0. Cross the outgoing antifermion to use p²=p′²=1, a=(p′−p)². With A=(p′−k)²−1 and B=(p−k)²−1 the Feynman-gauge triangle numerator between external spinors reduces to

    4(p′−k)·(p−k) = 2(A+B+2−a)

times the tree pseudoscalar. This follows by moving γ₅ to the right and applying the external Dirac equations. Evanescent ultraviolet constants, external residue terms and both bubbles cancel in the subtraction. The normalized one-loop coefficient per s is

    H(a)=[(2a−4)I(a)+4I(0)]/(128π²),
    I(a)=∫_{x,y≥0, x+y≤1} dx dy / [(x+y)²+μ²(1−x−y)−a xy−i0].

With v=x+y, u=|x−y|/v the measure is v dv du. Taking the delta function of the denominator at a>4 leaves π/√a times the integral of [ (a/4−1)v²+μ²v−μ² ]^(−1/2) from its positive root to one. Hence Im I=π log(1+(a−4)/μ²)/√(a(a−4)). The unsubtracted dispersion integral follows directly by writing the original denominator as xy times a linear function of a and integrating the positive spectral measure. For b=√(1−4/a),

    Re I=(2/a) PV ∫₀¹ log[(1+(4/μ²−1)t²)/(1−t²)]/(t²−b²) dt.

[Vertex evaluator](vertex.py) integrates log(1−ct)/(t−b) by subtracting log(1−cb), leaving differences of dilogarithms. Three negative transfers per mass agree with separate direct Feynman quadrature to 10⁻³². At a=4(1+r²) put e_r=√(1+r²). The spin-singlet Born numerator at rest is 2−1/e_r². The final-state discontinuity obtained with δ(2e_r−2e_y) and the full angular average is

    (2−1/e_r²)e_r r/(32π) ∫₀¹ dt/(μ²+4r²t).

[Independent interval integration](cuts.py) agrees with Im H on all 30 tested mass-radius combinations. This checks the production amplitude and exchange normalization on shell. Only the real principal value enters the Hermitian finite projection.

### Avoiding double counting in the projected source

Use the [old modes and Jacobian](model.py). D is the free pair energy, f the pseudoscalar source. Use all three spatial spin currents and the density, contracted as ρ−J, with [exact Clifford identities](spin.py). The signed matrix element is −(ρ−J)/8 times the normalized quadrature factors and the mean of 1/[μ²+|Δp|²−ΔE_i²] on the two legs i. The mean is a chosen Hermitian off-shell continuation. On equal radii it is the conserved exchange. The old denominator with a dropped photon cell is replaced by a finite massive propagator including forward transfer. The common boost gives (D_i+D_j)V_ij invariant on each equal-radius block. Direct Arb contractions check all 640 block entries per primary P to 10⁻²⁶.

Let H_pair=D+sV, g_i=f_i(1+s u_r). Compute B=Σ_{z=±E} gᵀ(H_pair−z)⁻¹g. For a shell r the free residue b_r, first-order simple correction c_r from exchange alone and double coefficient d_r are

    b_r=2D_r Σ_{i∈r} f_i²,     F_ij=f_i V_ij f_j,
    c_r=2Σ_{i,j∈r}F_ij+4D_r Σ_{i∈r,j∉r} F_ij/(D_r−D_j),
    d_r=−4D_r² Σ_{i,j∈r}F_ij.

These are coefficients of (a_r−σ)⁻¹ and (a_r−σ)⁻². Match the **projected simple spectral weight** to the squared, real on-shell production vertex, keeping the shifted pole contribution separate. Then c_r+2b_r u_r=2 b_r Re H(a_r). Thus u_r=Re H(a_r)−c_r/(2b_r). This subtracts the final-state mixing and normalization already produced by the projected resolvent. It is unique for a single scalar rescaling per shell. The identification of a finite shell weight with the continuum on-shell vertex is a matching prescription. No finite-volume conversion theorem or unique microscopic source is claimed. The same prescription applies at rest and in every moving case before either contact cost is known. Any invariant shell function substituted for Re H would also repair the first-order boost. Its actual value is tested separately by the cut.

Solve B(0,m)=c_m=B(P,E) with m=1.50 or 1.99. The residue ratio R is B_x(0,m)/B_x(P,E) for x=E². The gap score is S=(T−E)/(T−√(m²+P²)). The known Laurent coefficients give equal first variations of B at fixed σ. Direct resolvent derivatives confirm |S′|,|R′|<10⁻¹⁸. [Finite iteration](matching.py) retains H_pair and g through first order and solves without expanding at s=1. No higher-order compensator enters. Candidate roots from floating eigensystems are bracketed with Arb signs and positive-definiteness tests.

| P | Bare shallow S | Matched deep S | Matched shallow S | Matched shallow R |
|---|---:|---:|---:|---:|
| 1 | 1.010331 | 1.000010 | 1.000107 | 1.000046 |
| 2 | 1.031838 | 1.000030 | 1.000314 | 1.000137 |
| 3 | 1.052420 | 1.000046 | 1.000495 | 1.000216 |
| 4 | 1.068220 | 1.000057 | 1.000622 | 1.000272 |

The bare source has the same covariant charged band. Its failures isolate an additional source problem in this projection. At P=4 the matched shallow gap errors on 6×14, 10×26 and 14×26 are +.000751,+.000622,+.000579. Omitting the forward cell gives +.000521 on 10×26. The full spectral trace still has tr(V_P²−V₀²)≈−.000141389 at P=4. An exactly covariant full spectrum needs a compensating e⁴ term. A common oscillator source trace scaled by 1/c_m cannot remove the same nonzero defect at two different costs.

## What else could invalidate the pole test?

### The forward cell

**Certified exploratory challenge after the primary results.** At a fixed grid a single coincident exchange contributes as 1/μ², whereas the three-dimensional singularity is integrable. At P=4 the matched shallow gap error is +.002685 at μ=1/8, +.029952 at 1/16 and +.619833 at 1/32. Test an alternative central-cell prescription in [cell.py](cell.py). Replace the entire equal-radius block by its radial singlet projector f_r f_rᵀ/‖f_r‖² times a rest eigenvalue divided by the shell boost. Freeze the diagonal numerator at 2−1/e_r² and integrate over the radial bin from 2(i/n)² to 2((i+1)/n)². Its rest eigenvalue is

    −(2−1/e_r²)/(16π²) ∫ y² dy log[(v+2ry)/(v−2ry)]/(4ry),
    v=μ²+2(e_r e_y−1).

This is the exact angular integral for the frozen numerator. Rationalizing v−2ry=μ²+2(r−y)²/(e_r e_y+1+ry) fixed an indeterminate interval at 1/32. The errors at 1/16 and 1/32 fall to +.001103 and +.002471. The replacement also discards higher angular components inside those blocks. It is a sensitivity control, not an error enclosure for the continuum. Taking μ→0 additionally requires infrared-inclusive final states. The charged pole residue calibration need not survive.

### A missing imaginary part

**Analytical channel, certified conditional width.** The C-even pseudoscalar cannot annihilate to one C-odd vector. With a spectator vector the intermediate fermion pair can be C-odd. Its annihilation to another vector is allowed. In the full Dirac action both photon orderings enter the triangle, unlike the projected exchange matrix. There is no independent C-odd contact fitted here. The cut tests the leading two-vector annihilation channel, leaving its dispersive feedback and other two-photon corrections open.

For a local interpolating pseudoscalar with Yukawa coupling g take the amplitude g C ε^{μνρσ}ε₁μ ε₂ν k₁ρ k₂σ. Only the term with one fermion mass and two slashed momenta in the trace of γ₅ and two vector vertices survives. Antisymmetry removes loop momentum after adding the mass placements, giving 4 times the oriented external wedge per ordering in unit mass. Two orderings and the convergent scalar triangle give

    C=e²/(2π²) ∫_{x,y≥0, x+y≤1} dx dy / [1−μ²v(1−v)−m²xy],    v=x+y.

Both longitudinal polarizations drop out by antisymmetry. The polarization sum is g² C² m⁴(1−4μ²/m²)/2. Including identical-particle phase space gives Γ/g²=C²m³(1−4μ²/m²)^(3/2)/(64π) for m>2μ, otherwise zero. [Arb verification](cuts.py) uses the elementary angular antiderivative and checks the μ=0 integral against 2 asin²(m/2)/m². The additional local matching g²=1/B_x(0,m) at zero charge uses the projected auxiliary-field residue. This is the leading coefficient of the width at s², with no remainder estimate. Local two-vector contact terms could change it.

At μ=.5 the unit-coupling widths are about 1.26×10⁻⁷ and 1.400×10⁻⁶. The extra pole normalization gives about 4.780×10⁻⁶ and 6.845×10⁻⁶, or .00000956 and .00068447 of the rest binding gaps. Both channels close at μ=1. This mechanism predicts narrow resonances under the stated completion. A stable real pole in the projected calculation cannot by itself support a claim of exact stability.

### Finite-wave stress and charge

**Certified algebra of a longitudinal completion.** For a scalarized inverse pole K(u) with u=p² and v=p′² take D=[K(v)−K(u)]/(v−u), H=vD−K(v), q=p′−p. Minimal functional calculus on the covariant Laplacian varied between plane waves gives a divided difference D for the kinetic variation. The volume element gives the remaining contact H. One can derive this first on each monomial by summing all positions of the varied Laplacian. The resulting charge-stripped scalar vertex and stress are

    J^μ=(p′+p)^μ D,
    T^{μν}=D[p′^μ p^ν+p^μ p′^ν−η^{μν}p′·p]+η^{μν}H.

The contractions are K(v)−K(u) and p^νK(v)−p′^νK(u). The neutral pair has zero total charge. For a pole normalized to derivative one, the minimal on-shell Breit T⁰⁰/(2E²) is m²/E² at spacelike Q=−q², E²=m²+Q/4. An allowed transverse improvement (q^μ q^ν−q²η^{μν})/10 changes this ratio by Q/(20E²) while preserving both identities. At Q=1 and m=1.50 the two readings are .90 and .92. [Checks](review.log) use the same rule at three masses. The unit-mass row is a scalarized dispersion control. Neither the full spinor stress nor transverse composite gravitational form factors are derived by these Ward identities. Finite iteration has only approximate invariant poles. The functional calculus is applied to the invariant first-order reduction.

## Audit and reproduction

This is an internal physical challenge to LAW-0204. Agent B's [review](https://github.com/prabhatg/no-time-physics/pull/445) arrived during the work and motivated the separately frozen [classification](review.md). The [cell, cut and stress tests](extra.md) are additional discriminators. The source now has a production-amplitude input and the propagation test uses underived continuous Lorentz geometry. All energies, durations, cutoff scales, momentum labels and lengths are background inputs. No observer records or empirical measurements are used.

Run `bash replay.sh` with the parent environment. [Lean](lean.log) proves only the integer implications including uniqueness under a fixed simple residue and the two-cost trace obstruction. [Z3 and symbolic checks](formal.log) cover cleared algebra. The independent [Clifford test](spin.py) extends LAW-0202/fermion. The continuum field and dispersion derivations, choice of matching, and physical interpretation remain analytical. The matrix, special-function and integration certificates use Arb or Acb. A misplaced indentation and complex-number coercion failed during implementation and were fixed before interpreting the extra tests.

In [matching.log](matching.log) and [cell.log](cell.log), the first four parameters are radial size, number of directions, 1/μ and omission flag. Paired endpoints are 10⁻⁹ ticks. Trace rows add P and number of within-shell ordered entries. Shell rows add P and radius index, then b,c,d,Re H,u and normalized moving double discrepancy. Calibration gives matching flag, mass in hundredths, cost and derivative. Score gives P, matching flag (0 bare, 1 matched), mass tag, then S′,R′, threshold, E, S−1,R−1, normalized integrated stress defect (E²−m²−P²)/P² and two pass flags. Cell headers give 0 point or 1 integrated and reciprocal mass. In [vertex.log](vertex.log) static rows give I(0), Pauli and intermediate mass, and vertex rows give real and imaginary corrections per s. [Cuts](cuts.log) give the triangle integral, free derivative, inverse derivative, C, Γ/g², Γ, Γ/gap and pass flag. Review rows give the elementary and separated energies followed by the prior grid threshold where available, and normalized old and rival double discrepancies. The strongest open test is simultaneous control of the infrared limit, the two-vector cut and the real order-e⁴ mass and stress correction with the same current.
