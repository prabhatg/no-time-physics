# A clock and diameter without an interior marker

[Primary protocol](plan.md) · [Algebra and bounds](untagged.py) · [Primary scores](untagged.log) · [Finite pulses](finite.md) · [Fisher test](fisher.log) · [Replay](replay.sh)

The [LAW-0225 reader](../../LAW-0225/records.md) needed an event tagged at the shock on an observer's geodesic. **Remove that event entirely.** Give the instrument just two ordered tips, their complete interior order and an independent flat reference interval at the same unknown density. The fraction of events with few predecessors, and the corresponding fraction with few successors, locate a single positive shock in a restricted family. The method also admits a finite-duration test. No directional tags, timestamps, ruler marks or supplied position within the interval enter either estimator.

| Inference | What survives |
|---|---|
| Clock | In the tested continuous impulse class, relative duration error ≤.0705% at 10¹⁵ expected flat events. |
| Transverse distance | At the same exposure, relative error ≤.687% for the diameter at the shock and separately for the largest cross-section. These need not agree. |
| Location | Absolute error ≤.00470 of the affine span. Zero amplitude carries no location information. Arbitrarily weak pulses preclude a uniform guarantee. |
| Unknown duration of the incident pulse | On a 19-member [finite library](finite.md) of constant-density pulses, the first tested exposure guaranteeing unique classification is 10¹⁸. Imposing the impulse law on a finite pulse can bias distance by 5.61% while duration is accurate to .46%. |

These are simultaneous bounds per design under the specified Poisson model. They are sufficient exposures, not claims about minimum sample costs. The estimates are functionals of a record **law**, with assumptions on the source and observer. Preparing a calibrated density, complete diamond, isotropic incident wave and geodesic axis tips still requires external structure. A fundamental metric generating exactly these records remains possible.

## Geometry shared by the tests

**Analytical.** In 3+1 dimensions use the uniform disk branch of [the supplied Einstein null-wave solution](../../LAW-0225/pulse.md). Remove the transverse-independent term by a common shift of v. In the disk the metric is

    ds²=2 du dv−dX²+K(u)|X|² du².

The radial source is uniform up to radius R. Assume the whole diamond for the quadratic continuation lies within the disk. This suffices because the logarithmic continuation outside gives a smaller potential than the quadratic and cannot make an exterior route cheaper. Use common affine u span U, shifted axis v separation V, normalized affine position z∈[0,1], and q(z)=U²K(u). A thin impulse has q=k δ(z−α), k=4GE U/R². The two axis endpoints are timelike. Their geodesic duration T satisfies T²=2UV. Treat disconjugate rays only, before the first focus. The tests are scale-free. Choose T/R sufficiently small, for example .2 for the impulse cells, so even the largest section fits.

Let S(l,z) solve the scalar Jacobi equation f″+qf=0 with f(l)=0, f′(l)=1. Write

    D=S(0,1),      j(z)=S(0,z)S(z,1)/D,      W=6∫₀¹ j(z) dz.

For a curve from one tip to a specified section, the least v cost is half the integral of transverse speed squared less the quadratic potential. Evaluation on the Jacobi solution reduces that cost to a boundary term. The two costs add to |X|²/(2Uj) by the Wronskian identity. Thus at z the available v width is V−|X|²/(2Uj), the maximal radius squared is T²j, and the physical diameter is d(z)=2T√j. Integrating the disk and then z gives volume πT⁴W/24. The density of the latent position is 6j/W.

This defines transverse distance on a null slice by the Euclidean metric on its quotient by null generators. It gives a **diameter**, not the length between two arbitrary pieces of matter. The latter would require endpoint locations or their opening angle. Neither the observer's accumulated time on a bent path nor an arbitrary spacelike geodesic distance is identified by these data.

## Continuum inversion for more than one profile

**Analytical.** A positive Jacobi solution a(u) gives a conformal chart by dξ=du/a², X=aY and v=ṽ+aa′|Y|²/2 with a′ in physical u. Substitution cancels the cross terms and gives ds²=a²(2dξ dṽ−dY²). One can take a proportional to S(0,z)+S(z,1) under the positivity hypothesis. Normalize ξ to x∈[0,1]. With H=6∫x(1−x)a⁴ dx use the [full lower-tip distribution](../../LAW-0223/inverse.md). A random point's lower subvolume fraction equals Z²F(x), with Z density 2(1−Z), independent of x. At infinite density the empirical predecessor fractions reveal this distribution.

Define G as the CDF of F(x), g=dG/dF and J=G−F. If P(s) is the survival function of the square root of the lower subvolume fraction, differentiating the triangular kernel gives

    G(s²)=1−P(s)+s P′(s)−s²P″(s)/2,
    J(F(x))=x(1−x)F′(x),         g(F(x)) F′(x)=6x(1−x)a⁴/H.

The first identity is used only in the interior, with one-sided limits where needed. The second follows by subtracting F(x)=(6/H)∫₀ˣ y(1−y/x)a(y)⁴ dy from the marginal CDF. Write Tflat for the duration of a flat interval with the same volume. Then

    (T/Tflat)² = ∫₀¹ √[g/(6J)] dF,
    z(F) = ∫₀ᶠ √[g/(6J)] df / (T/Tflat)²,
    [d(F)/Tflat]² = 4√(gJ/6).

Here the middle integral runs from 0 to the current value of F. Indeed T²/Tflat²=∫a²dx/√H and d²/Tflat²=4x(1−x)a²/√H. Substituting the two identities eliminates the arbitrary projective gauge of the conformal chart. The maximum over F needs no slice tag. For regular pulses one can also infer q from j=(d/2T)² via 4qj²=(j′)²−2jj″−1 in z coordinates. A jump in j′ gives the impulse strength −Δj′/(2j). These formulas are for exact distributional data. Differentiation makes them hazardous estimators with noise. The finite bounds below instead use a pair of low-order coefficients.

## Three thresholds at each tip

**Analytical with algebra checks.** In an initial source-free wing take z affine. There j(z)=z(1−Bz) for a constant B. The diamond up to any event in this wing is flat. With v measured above the minimum needed to reach that event, in units of V, its squared duration relative to T² is zZ. The transverse disk integration gives Z density 2(1−Z) at each z. Thus √F=z/r there, where r=√W. Integrating 6j/W gives

    G(s²)=3s²−2b s³,         b=r B.

Use the same statement at the upper tip with coefficient c and successor fractions. The survival function P in the lower wing obeys P‴(s)=−12/s+12b. Its two unknown coefficients of s and s² depend on the rest of the profile. A cubic divided difference removes both. At thresholds s₁=.06, s₂=.18, s₃=.24 define

    b = Σᵢ [P(sᵢ)−1+6sᵢ² log(sᵢ)] / [2sᵢ ∏ⱼ≠ᵢ(sᵢ−sⱼ)].

Use the same weights for c. These thresholds refer to square-root predecessor or successor fractions, not the locations of events. In the impulse class below both wings extend to at least (1/3)/√1.75>.24 in this variable. No exact shock location is an input.

For a single impulse set u=kα(1−α)/[1−kα(1−α)] hereafter as a dimensionless focusing parameter. The jump condition is f′₊=f′₋−kf. It gives

    r²=1+2α(1−α)u,
    b=r[1−u(1−α)/α],       c=r[1−uα/(1−α)].

Let A=r−b, B*=r−c. Solve

    r³−r−2 A B*/(√A+√B*)²=0,       r≥1,  r>max(b,c).
    α=√B*/(√A+√B*),                u=√(A B*)/r.

The left-hand derivative is 3(r²−1)+6α(1−α)>0. Hence a compatible positive solution is unique. Bisection with Arb enclosures checks all twelve noiseless cases. At finite exposure keep the **set** of candidates in the class whose predicted coefficients are within their count radii. Reject an empty set or insufficient occupancy. Report the resulting range or any point from a feasible model. Projection to one arbitrary root outside the class carries no coverage guarantee.

Clock and distance now separate. For expected counts n,n₀ on the pulse and flat panels, T/T₀=(n/n₀)^(1/4)/√r. The shock diameter squared in T units is M=4α(1−α)+2(r²−1). For the maximum over all sections, take the maximum of

    v² M + 4l v(1−v),        0≤v≤1,    l∈{α,1−α}.

This follows from the wing parabola, with v running from each tip to the shock. The answer is M unless some 2l>M, in which case the wing gives 4l²/(4l−M). At α=1/3 and u=1/4 the two diameters are 1.054093 T at the shock and 1.069045 T at the maximum. Confusing the targets already exceeds 1%.

## Finite coverage, including all shared points

**Analytical with Arb comparison.** Condition on n interior points. Each predecessor count for a fixed event conditional on its position is binomial with n−1 trials and success probability equal to the lower volume fraction. The square-root estimate differs from its ideal value by more than δ with probability ≤2 exp[−(n−1)δ²] from the binomial Chernoff inequality and KL ≥ squared Hellinger distance in the convention ∑(√p−√q)². Choose δ=√[log(400n)/(n−1)]. Union over all n events and both tips costs .01. No independence between different observed counts is assumed.

At each threshold s compare empirical survival at s to the latent iid survival at s±δ. Applying Hoeffding at 12 shifted thresholds costs .01 with ε=√[log(2400)/(2n)]. Since |P′(x)|≤1/(2x) by maximizing 2(1−x/y)/y over y≥x, the survival error is at most ε+δ/[2(s−δ)]. Sum with absolute divided-difference weights for each coefficient radius e. The conditional reader uses its observed n. For design bounds the code uses m=λ/2 in place of n, where λ is the smaller design floor on the expected flat counts, and gates out n<m. In the grid λ is the mean flat count for the true T and for the independent reference, while the actual pulse mean is λW≥λ. This equality is not supplied to the reader. Each count differs from its own mean by at most fraction ρ=√[3 log(160)/λ] except with combined probability .025. Since ρ<.5 the same event implies the occupancy gate. Joint failure ≤.045.

To propagate, put γ=2e. Any selected compatible model differs from truth in each coefficient by ≤γ. Along the straight segment between feasible triples (r,b,c), A/B* stays in [1/4,4] and √(A B*)≥1/4 by concavity. The derivative of the root equation in r is at least 4/3, and the sum of the absolute coefficient derivatives is 2[α³+(1−α)³]≤2/3. Integrate the derivative along this segment to get |Δr|≤γ/2. The sum of the two absolute derivatives of α in A,B* is [α²+(1−α)²]/(2√(A B*))≤10/9. Thus |Δα|≤5γ/3. It follows that

    |ΔM| ≤ (4/3)(5γ/3)+2√1.75 γ = C.

The maximum over the wings obeys the same bound since 2|Δα|≤C and v²+2v(1−v)≤1. Both squared ratios are at least 10/9. The clock ratio and its reciprocal are bounded by [(1+ρ)/(1−ρ)]^(1/4)√(1+γ/2), and the two diameter ratios by this quantity times √(1+9C/10). These bounds include template uncertainty. In [the scores](untagged.log) λ=10¹² gives inconclusive 2.02% clock and 18.85% diameter bounds. At 10¹⁵ both pass. No sample of 10¹⁵ events was simulated.

## Why weak shocks defeat a uniform result

There is no location Fisher information at zero amplitude. A stronger finite example uses x on the same flat conformal diamond with either of two profiles a(x)=1/[1+v(x−s)₊], s∈{1/3,1/2}, v=10⁻¹³. These are exact positive impulses since d a/d(affine coordinate) jumps by −v. The full unnormalized affine span is L=s+(1−s)/[1+v(1−s)], so α=s/L and k=vL. The base flat diamond has mean λ=10²¹. The square-root intensities differ by at most 2v times the flat square-root intensity. Poisson affinity is exp(−∫(√f−√g)²/2), so even the full point processes have total variation ≤2v√λ<.00633. Passing to order cannot increase it. Yet shock-section diameters approach .942809 and 1 in common flat units. Their 1% intervals are disjoint. A 95% estimator working for both would give a test with total error at most .10, impossible when the minimum sum of errors exceeds .9936. This concerns the section at a nearly invisible impulse. The largest diameters both approach 1.

With variable visibility the situation is worse. Retain independently at each chart point with probability min(a₁⁴,a₂⁴)/aᵢ⁴ to give the same full visible law. This rival requires access to the profile and location. It falls outside the complete iid exposure assumptions. No coordinate clock or fundamental metric has been ruled out.

[Finite pulse and information tests](finite.md) · Run `bash replay.sh` here with the parent packages.
