# Does a link supply the required tail?

[Forecast](plan.md) · [Proof of the limit](Tail.lean) · [Arb](paths.log) · [Spectral test](cut/README.md)

## What would count as agreement?

Keep the [parent](../LAW-0214/calibration.md) doubled linear functional with a difference field multiplying the retarded inverse applied to the average field. Test a common scalar and transverse traceless inverse H, with the latter carrying the Planck normalization. This identification, flat cone, metric projectors, spectral subtraction and the absence of other contacts are hypotheses. No nonlinear Einstein dynamics follows. Use [91-group stress weights](../LAW-0213/species/README.md), μ=dS/B, B=8 log(2)/3, M_P²=B/(2π), M_j=∫t^j dμ. A photon contributes P dt on [0,1] to dS, P=1/3. Write Q for squared spacelike momentum or squared temporal Laplace frequency in tower units. Take

    X_g(Q)=∫ t/(t+Q) dμ,     H_g(Q)=Q X_g(Q).

**Proved in Lean.** Tail.matter and strict give the limit

    Q [H_g(2Q)−H_g(Q)] → M₂/2 > 0

for integrable channels, nonnegative squared masses, finite second moment and nonzero mass on a set of positive measure. Tail.atom divides the integrand into t²/[(2+t/Q)(1+t/Q)], providing domination. The photon alone gives 1/(48 log 2) ≈ .03005615. Tail.bounded proves zero for a contact minus any remainder bounded by C/Q² on the positive line. The same limit only needs this bound eventually, by changing the function below the cutoff. A bounded retarded density in the four-cone obeys it since the transform of one is 8π/Q². These are statements about averaged linear responses.

## An explicit order dynamics

For a Poisson order at supplied intensity n, use the [Johnston construction](https://arxiv.org/abs/0806.3083) and [finite-density expansion context](https://arxiv.org/abs/1411.2614). On a finite interval let L have weight c_j/(2π√(6n)) for a strict predecessor with j interior points. All other entries vanish. Compare c=(1,0,0) to (4,−12,8). With parallel transport attached, powers transform at the endpoints. For the vacuum symbol the transports are flat. The strictly triangular inverse is a finite series.

    G_t=L(I+tL)⁻¹,     H=∫ t(I+tL)⁻¹ dμ = M₁ I−∫ t²G_t dμ.

**Analytical.** In a path sum, insertion of Poisson chain points gives one factor n per integrated point. Consecutive open intervals of a chain are disjoint, and no other chain point is in them. Their independent counts make each mean power a convolution of the one-step means. A sufficiently large Laplace damping makes the absolute one-step norm times t less than one uniformly on the tower, justifying summation. Elsewhere use continuation from this domain. Off-axis poles preclude simply assuming a convergent undamped transform.

At depth τ put σ=τ²−|x|², a=√(nπ/24), q=Q/a. The one-step mean density inside the cone is √n e^(−a²σ²) P_c(a²σ²)/(2π√6) with P_c(x)=Σ c_j x^j/j!. The transform of the positive sheet δ(τ²−|x|²−σ) is 2π√σ K₁(√(Qσ))/√Q by radial integration. Substitute U=aσ, z=√(qU) to obtain

    F(q)=Q L_n(Q)=E[P_c(U²) z K₁(z)],     dPr(U)=2 exp(−U²)dU/√π,
    X_n(Q)=H_n(Q)/Q=∫ t/(Q+tF) dμ=X_g(Q/F)/F.

Here L_n denotes the transformed mean. The plain F equals the previous four-layer normalized inverse X₀(Q/√n) exactly. In the [parent formula](../LAW-0214/calibration.md), tilt by hR, then multiply R=w/(ky) by an independent uniform V on [0,1]. The tilt gives w² gamma of shape 3/2 and y exponential. Integrating over w gives Vw half Gaussian. Integrating exp(−QVw/(√n k y)) over y gives zK₁(z) since q=4Q/(√n k). Using that same factor *inside* the new resolvent changes the observable.

For the ordinary link zK₁(z) decreases from one. For the signed correction integration by parts twice implements (U∂_U−1)², yielding zK₁+z²K₀/2+z³K₁/4 with derivative −z⁴K₀/8 in log q. Hence both F lie strictly between zero and one for q>0. [Shell.inverse](Shell.lean) and [Budget.bias](Budget.lean) prove the substitution and single-channel bounds giving X_g≤X_n≤X_g/F. The continuum limit at fixed Q is correct.

At fixed n, instead, rescale the cone coordinates by √Q. Domination by a constant times the damped cone volume gives

    Q² L_n(Q) → 4c₀√(n/6),   Q² (M₁−H_n(Q)) → 4c₀√(n/6) M₂.

Thus the requested **1/Q coefficient in the deficit is zero at every finite density**. Infinite valence far down the cone cannot change this short-distance behavior. This also explains why small fractional error in X at very large momentum is weak evidence. The contact dominates.

**Dimensional correction to review 465.** In 1+1 the retarded massless Green function is half the indicator of the *interior* of the future cone, including the boundary up to null sets. Apply 4∂ᵤ∂ᵥ to θ(u)θ(v)/2 in null coordinates. Its transform is 1/Q, so a bounded kernel works there. Summing all causal relations with weight 1/(2n) realizes the massless mean exactly. The [parent exponential inverse](../LAW-0214/layers.md) is a separate two-dimensional control. In 3+1 the massless propagator is a cone delta. A finite Poisson order has almost surely no exactly null pairs.

## Calibration and two independent crossings

**Analytical and Z3.** The Gaussian moment multiplier is R(j)=c₀+c₁(j+1)/2+c₂(j+1)(j+3)/8. Unit normalization R(0)=1 and cancellation R(1)=R′(1)=0 of both q log q and q terms uniquely give (4,−12,8), R(j)=(j−1)². Nonnegative coefficients fail [the solver test](shells.log). The coefficient of Q log(1/Q) in 1−X_n with gapped additional matter is P/B−1/(4a√π) for plain links and P/B for compensation. This follows by expanding F in the [convergent series](cut/README.md) and substituting. The inherited n=4.67328653325 almost exactly **erases** the logarithm in the plain composite. Compensation restores it for every n and thus cannot calibrate n itself. Retain the parent value without refitting and the independent stress-rate hypothesis n=∫t dS≈.2720096302. Neither rate nor the older .0652038379215 conversion follows from this rule. The latter is not used to infer these crossings.

**Arb with analytical truncation bound.** At the first crossing 1−X=1/101, at the paired crossing 3+X(4Q)−4X(Q)=.05. Target momenta √Q/M_P are .034513217 and .086818458. Evaluate both endpoints of ±1% of each target using the [inherited top and charge brackets](paths.py). For q<100 and |log q|<40 use 200 terms of the cut expansion, majorant 50j³ times the bare coefficient and q^j. The two-step coefficient ratio 1/[32j(j+1)(j+2)] bounds the tail by twice the first two omitted majorants. Values below are rounded.

| n | Ordinary brackets | Signed brackets | Ordinary excess at Q=4 | Signed excess at Q=4 |
|---:|---:|---:|---:|---:|
| 4.67328653325 | 0/2 | 2/2 | 5.475% | 1.322% |
| .2720096302 | 0/2 | 2/2 | 8.31% | 4.49% |
| 10², 10⁴, 10⁶, 10⁸ | 2/2 each | 2/2 each | see log | see log |

Opposite signs prove existence by continuity. Same signs are inconclusive. No uniqueness is inferred. At n=4.67329 the errors at Q=.01 and .1 fall from .936% and 3.74% to .00113% and .0401%. At Q=4 the matter target .03331956 and both readings .03514389 and .03376010 are far below the separate historical benchmark .1255112985611. This law changes the operator and uses the matter masses explicitly. It does not overturn the old two-gate exclusion under its own hypotheses.

For independent centered unit-variance source marks, the large-density squared-weight cost of bare L per smooth cone patch is multiplied by Σ c_j² Γ(j+1/2)/(√π j!)=16+72+24=112, integrating each exclusive layer probability across σ. Full propagated fields need their own correlations. The [cut test](cut/README.md) further rejects positive spectral representation even where the signed resolvent has no extra poles.

## Numerical value of the asymptotic discriminator

**Arb extension using the frozen intervals.** All nonphoton stress rows here have density jβ³, β=√(1−m/t), where m is the row threshold and U its upper endpoint. Integration by parts gives ∫ₘᵁ t²β³dt=U³β(U)³/3−m [U²β(U)/2−m(Uβ(U)+m atanh β(U))/4]/2. Adding P/3 and dividing by B gives [M₂=.06504655897](moment.log). Thus the required two-frequency limit is **.032523279485**. At the inherited rate, the plain and signed deficits have leading coefficients .22962538522 and .9185015409 respectively on the wrong power 1/Q².
