# Curvature from the mean causal response

[Protocol](plan.md) · [Lean](Cone.lean) · [Finite integrals](finite.py) · [Enclosures](finite.log) · [Diamond inference](diamond.md) · [Changing expansion](shape.md)

P means proved in Lean. C means certified by interval or exact checks. N means numerical. A denotes an analytical derivation with assumptions, outside Lean. The separate derivations below distinguish hypotheses from what the machine checks.

## A · Starting rules and established benchmarks

Use c=ℏ=1, +−−−, R=12H² in expanding de Sitter. Insert source and receiver in a Poisson order of four-density ρ. Put Lρ=√(ρ/6)/(2π) on a causal link, zero otherwise. Each intermediate event in a chain costs 1/ρ. The inverse at the continuum level is to have a zero mode for a constant neutral massless field. For a massive charged probe, couple through parallel transport, squared mass t and an independent curvature coupling ξ. The conformal value is 1/6. Test this choice against minimal coupling. The causal equation alone gives no partition function.

The link construction, the de Sitter propagator benchmark and the curvature term of the layer operator have prior literature. See [Nomaan X, Dowker and Surya](https://arxiv.org/abs/1701.07212), [Benincasa and Dowker](https://arxiv.org/abs/1001.2725) and [Belenchia, Benincasa and Dowker](https://arxiv.org/abs/1510.04656). The research question is how much of the correction can be calibrated from the same counts, with which errors and extension to other histories. No priority claim.

Use conformal time η, a=1/(1−Hη), unit scale factor at the upper tip. Let v=−Hη, r=H|x|, d=exp(T)−1 for a comoving past of proper age T/H. Put q=ρ/H⁴, S=(v²−r²)/(1+v). For two general tips replace the denominator by (1+v₁)(1+v₂) and the numerator by the squared conformal chord in H units. In the de Sitter embedding, 1+S/2 is the normalized invariant inner product. Timelike pairs can be centered on one comoving geodesic. The patch contains the whole causal interval of a pair in it. Its dimensionless four-volume is

    V(S) = (4π/3)[log(1+S/4) − S/(4+S)].

At r=0 integrate min(v,d−v)³/(1+v)⁴ over 0 to d with angular factor 4π/3. S=d²/(1+d). [Exact check](shape.py) compares derivatives and zero value.

The empty interval probability exp(−qV) follows from Poisson counting. With V=πS²/24+O(S³), the one-sided Gaussian has limiting normalization √(q/6)∫₀∞exp(−qπS²/24)dS=1. Thus the direct sheet converges weakly to L=H²δ₊(S)/(2π), where the delta is future directed with unit mass at zero. This equals the flat retarded sheet divided by a₁a₂. Direct differentiation gives

    (□g+2H²)φ = a⁻³ (∂η²−Δ)(aφ),

using a″/a³=2H². With the physical volume element this gives a unit source. These are background calculations. An event never reads conformal time to test if an intervening point exists.

## A/P · Global calibration and all depths

Use Jρ=∑Lρ/ρ at the top. On the complete patch the mean row is constant by homogeneity under translations and simultaneous dilations in shifted conformal coordinates. In the continuum,

    H²J = ∫₀ᵈ v/(1+v)³ dv = X²/2,     X=d/(1+d).                  (P, row)

Thus constant preservation in the infinite past gives C=1/J=2H². Write the retarded continuation as G=L+C L*G. The implied inverse shift is −C for minimal coupling. The control t+(6ξ−1)C equals t at ξ=1/6 by construction. Constancy does not fix ξ or quantization. In the infinite past the constant is a formal homogeneous solution of the homogeneous integral equation. This argument does not apply a retarded inverse to a compact source to create a constant out of nothing.

For a timelike pair in the centered chart, let Θ be the indicator of its causal interior and Y=S/(4+S)=(d/(2+d))². Integrating two radial deltas sets r=v=d/2. Their radial and temporal Jacobians give 1/(8π) in flat space, multiplied by (1+d)/(1+d/2)² from the two conformal sheets and the intermediate volume. Integrating one sheet over the interval truncates the row at d/2. Hence

    L*L = Θ (1−Y)/(8π),       L*Θ = Θ Y/(2H²).
    G = L + H² Θ/(4π).

**P** Cone.tail proves the scalar fixed-point identity after the radial reduction. Cone.unique forces the supremum of a bounded interior difference to zero on every finite diamond because the positive operator 2H²L* has row at most Y<1 there. **A** Smaller causal subintervals have no larger proper separation. Iteration therefore covers all depths on the bounded interior. The first correction loses fraction Y. One cannot replace this by a constant first correction over a long chord.

**A** At fixed deterministic coupling the same Poisson realization suffices for mean chains. In the factorial expansion at any ordered tuple, the successive open intervals are disjoint and contain no other tuple member. The conditional probability that every edge is a link is the product of the void probabilities. Integration against ρ per intermediate point cancels the step factors. This argument breaks for overlapping paths in a second moment, reusing a fitted calibration or conditioning on more of the history.

For smooth bounded detectors on compact causal windows, spatial integration at each time gap τ has an upper bound Kτ uniformly at large ρ. Indeed after the change from radius to flat squared chord the radial Jacobian is bounded by a constant times τ, all conformal factors are bounded above and away from zero, and V≥c S² on that compact invariant range for some c>0. The remaining half Gaussian has bounded mass. At a fixed list of nonzero gaps and directions the radial integrals converge by Gaussian localization. Boundary windows require null boundaries of zero detector measure or smooth smearing. Time ordering over a finite span D gives an n-edge bound proportional to KⁿD²ⁿ/(2n)! after integrating the last time. This permits summation in the smeared mean. It gives neither a pointwise variance bound nor an exact discrete Green inverse. A finite link matrix is strictly triangular.

## A/C · Finite preparation and a local competitor

A past cut at finite T gives C/(2H²)=1/X² even at infinite density. In the flat limit at fixed age A it falsely assigns C=2/A². Changing the cut to γv−√(γ²−1)r cosθ≤d changes the average of X² to d²/(d²+2γd+1) by integrating d²/(d+γ−√(γ²−1)cosθ)². This is an active change of preparation. Passive re-expression of identical points cannot change the order. On a finite history the top row reciprocal does not enforce K D 1=1 on all rows, with D a diagonal matrix of individual reciprocals. Empty rows occur, and the neighbor's reciprocal differs from the receiver's. In a general cosmology even an exact conformal inverse would require □(6/R)=0 to justify J=6/R everywhere that R is nonzero.

Can the local term be recovered from the link curve? Use m=0,1,2,3 intervening points with coefficients 1,−9,16,−8. Their means are the integrals of q exp(−qV)(qV)^m/m! against dimensionless volume. Equivalently differentiate the link mean divided by q with respect to the thinning density, multiply by q(−q)^m/m!. These estimates from one order are correlated. Use the layer convention with continuum limit −R/2 on a constant and put

    B/H² = 4√(q/6)[−1+qπ∫ f(S) exp(−qV) P(qV) dS],
    P(t)=1−9t+8t²−4t³/3.

With x=v/(1+v), the angular and radial volume is π f(S)dS, where f=2∫sqrt(x²−S(1−x)) dx from its positive root to X. For a diamond the upper endpoint is (d²+S)/(d²+2d) obtained by imposing r≤d−v. The primitive at that endpoint is

    h=x+S/2, m=S(1+S/4), j=√(h²−m),
    f=h j−m log((h+j)/√m).

For the tilted cut in the small-S integration range solve [d−(d+γ)x]²=(γ²−1)[x²−S(1−x)]. Below the lower root all angles contribute, between roots the integrand is j+[d−(d+γ)x]/√(γ²−1), above the upper root none. At γ=2, d≥e−1 and S<.1, d/(d+2) is above the radial root. This gives the two signed square roots in [finite.py](finite.py).

For z=√(24V/π), S=z+z²/6+O(z³). The logarithmic part of f dS/dz is (z/2+3z²/8+O(z³)) log z. The other terms are smooth at zero, for fixed T>0. Smooth changes supported away from the apex on a finite cone, and the tilted cut transverse to it, change only the regular terms through this order. With u=(k+1)/2,

    ∫₀∞ t^k exp(−t²) P(t²) dt = Γ(u)/2 · [−(u−1)(2u−3)(2u−1)/3].

The three zeros remove the Taylor terms k=0,1,2. Differentiating in k gives the log integrals 1/12 and −√π/12 for k=1,2. With t=z√(qπ/24) this cancels the −1 and gives B/H²→−6, with error O(log q/√q) for fixed smooth cuts. Taylor remainders on a small neighborhood are bounded by a constant times z³(1+|log z|), and the exterior is exponentially suppressed. **C/P** [Exact algebra](shape.log) and Cone.logarithms check coefficients. The asymptotic argument is A. Thus C=−B/3 is a local alternative, badly noisy in [actual samples](score.log).

**C** [Finite intervals](finite.log) use analytic Acb quadrature at 180 bits. Omit widths 10⁻³⁶/√q at both ends with bound 100, since f≤1 and |P(t)|exp(−t/2)<40 by separate maxima. Above S₀=96/√q where reached, qV/2 has increasing log-coordinate derivative λ=(2πq/3)[S₀/(4+S₀)]²>1. The omitted integral is bounded by 100 S₀ exp(−qV(S₀)/2)/(λ−1). For large q use log(1+S/4)−S/(4+S)=u² ₂F₁(1,2;3;u)/2 with u=S/(4+S). Quadrature and the analytical error bounds concern expectations.

At q=10⁶ and T=6 the comoving and tilted rows give 1.009655 and 1.014674 in units of 2H². Only the former passes. The local estimates give .980782 and .980781, both fail. At q=10¹⁰ the tilted row still misses at 1.010029, the local estimates pass. Rescaling H=.5,1,2 at fixed q gives the same dimensionless results. No absolute intensity is inferred.
