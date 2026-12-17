# One covariant regulator preserves the vacuum and still loses gravity

**Certified under the free determinant reduction.** A common filter on all kinetic eigenvalues can keep the flat vacuum zero, the calibrated soft Newton response fixed and the conserved current and shear cuts positive. It requires **enhanced** spectral weight in part of the band. With the slope fixed by this same action, the shear response crosses zero at k≈.118914 at cutoff 128. A slope chosen independently would conceal the problem at low momenta. No positive ultraviolet completion follows.

[Forecast](plan.md) · [Freeze](freeze.sha256) · [Lean](Filter.lean) · [Exact and Z3](guards.py) · [Arb](score.py) · [Panel](panel.log) · [Exploratory tests](extension.md) · [Direct shear](direct.csv) · [Replay](replay.sh)

This is an independent challenge within Agent A. I used the prior [field operators](../../LAW-0203/stress/README.md), [stress cut](../../LAW-0204/spectral.md) and [current cut](../../LAW-0204/photon/README.md). These are response functions about a supplied smooth four-dimensional Euclidean metric. Infinite flat reference, decaying or periodic variations, external U(1) field, ℏ=c=1, the mass unit, unit charges and the cutoff remain inputs. There is no observational material sample or dynamical clock here. Metric time and distance are both permitted.

## The action and the two calibrations

**Analytical construction.** Use the same complex scalar operators −∇²+x+ξR and squared Dirac operators with the spin connection, magnetic spin coupling and curvature R/4. Include the usual relative trace weights 1 and −1/2. In every determinant replace log λ by

    log λ − a log(λ+Y) + b log(λ+Y/2) − c log(λ+Y/4),      Y=Λ².

This prescription varies covariantly with the metric and gauge background. The same shifts act on both vertices and contact terms. Signed noninteger determinant powers are regulators. Their interpretation as extra particles would require separate justification. Let U=(0,Y,Y/2,Y/4), W=(1,−a,b,−c). Every sum below uses one common proper-time lower limit before removing it. Write C=S−2D and H=(1−6ξ)S+D with the [specified tower](guards.py). Its vanishing moments ΣC,ΣCx,ΣCx² and ΣH,ΣHx persist under every common shift t of x. Hence each shifted tower has finite flat and Newton coefficients

    F(t)=Σ C (x+t)² log(x+t)/2,        N(t)=Σ H (x+t) log(x+t).

These are 16π² times the vacuum density and 6π/G. The logarithms use the supplied squared mass unit. Solve

    ΣW=0,      Σ W F(U)=F(0)=0,      Σ W N(U)=N(0)=8 log 2.

Only the first condition is ultraviolet convergence of the current and shear logarithms. The last two are imposed calibrations. The weights are unique on the chosen three shifts at each test point by interval exclusion of a zero determinant. The action supplies no independent explanation of those shifts or the tuned tower.

**Proved limiting algebra, certified moments.** At large t,

    F(t)=168/(6t)−3780/(24t²)+O(t⁻³),
    N(t)=45/(2t)−(777/2)/(6t²)+O(t⁻³).

The two leading coefficient vectors are independent. Row reduction followed by rescaling by Y and Y² therefore has a nonsingular limiting system imposing a−b+c=1, a−2b+4c=0 and a−4b+16c=0. [Lean](lean.log) fixes (a,b,c)→(8/3,2,1/3). A single subtraction at Y alone leaves −F(Y)<0 and shifts Newton by −N(Y)<0 in every case.

### Why ordinary attenuation fails

**Analytical sign argument with [exact polynomial check](guards.log).** For proper time τ>0 set u=exp(−τ/2). The flat heat trace C(τ)=Σ C exp(−xτ) factors as u(1−u)³ times a polynomial in u with exactly one sign change in the descending coefficient list. The quotient is positive at zero and negative at one. Descartes' rule and continuity give one crossing. Thus C(τ) starts negative and ends positive. Its integral against dτ/τ³ vanishes. Any bounded nonconstant nondecreasing proper-time profile, varying on a set of positive measure, makes that integral strictly positive. Subtract its value at the crossing to see the sign. The effective vacuum has the opposite sign. This excludes every ordinary monotone attenuation of this form without an extra vacuum term. Our profile Σ W exp(−Uτ) is positive but must overshoot one. This is a statement about proper-time profiles, distinct from an arbitrary attenuation of a timelike cut.

## Response and sign tests

Use β=√(1−4x/s), with each cut zero below threshold. In the prior normalizations the current and shear shapes are

    J=[S β³+2D β(3−β²)]/3,      T=[S β⁵+D β³(5−2β²)]/30.

Evaluate them at x+U and sum with W to get Jᵣ,Tᵣ. They increase with β. For either shape write f,g,h,j for values at shifts 0,Y/4,Y/2,Y. The regulated value is

    (1−c)(f−j) + c(f−g) + b(h−j).

**Proved sufficient algebra** for cleared common denominators in Lean, certified for reals by Z3. This is positive above the light threshold for 0≤c<1,b≥0. The same test works for the proper-time profile. Consequently the constant-field magnetic cost retains its positive sign because both 1−y/sinh y and y coth y−1 are positive for y=τ|eB|>0.

**Failed sufficient condition, then exploratory refinement.** At Λ=4, c=1.05334469 exceeds one. At 8,16,64,128 the initial test passes. For the failed case use instead

    (f−g) + (1−c)(g−h) + a(h−j).

For β at the first three shifts write r>q≥p≥0, clipping at zero. Then r²−q²≥q²−p², so q−p≤(5/2)(r−q). Scalar shapes have increasing derivatives. The Dirac shear derivative 5β²(3−2β²) on [p,q] is at most three times its minimum on [q,r] by bounding it by 15q² and 5q² respectively. For the Dirac current the second secant slope divided by the first is (3−q²−qp−p²)/(3−r²−rq−q²)≤4. Therefore g−h≤10(f−g) for every shape. For the proper-time profile this follows from 1−u≥u−u² with u=exp(−Yτ/4). The [Z3 checks](sharper.log) suffice when c<1.1 and a>0, including Λ=4.

**Certified at finite cutoff.** With Q=k² and w=v(1−v), the transverse coefficient is

    z(Q)=16π² Z(Q)=−Σ W ∫₀¹ [S(1−2v)²+8Dw] log(x+U+Qw) dv
        =∫ Jᵣ(s) ds/(s+Q).

The last equality follows by integrating over s from each shifted threshold (x+U)/w with a common upper limit and cancelling its logarithm. This positive cut admits a positive transverse response. For a finite positive discretization, Qz has positive derivative away from its negative poles, so the reciprocal has interlacing poles with positive residues and a nonnegative constant at infinity. Positive quadrature approximations converge on the positive axis. This tests only the transverse quadratic kernel.

At Λ=128 the weights are approximately (2.667807,2.001711,.333904). The soft z(0)=1567.95819 drops to 1562.24008 at k=.5. At s=4Y the current and stress densities exceed their free values by 168.922 and 6.134. Both excesses are positive at all five cutoffs. Even at Λ=4 the soft coefficient is 571.294, different from the heat calibration of about 316.018 used in the parent test. This alternative changes that calibration and violates its spectral cap.

The price of removing the regulator is z(0)=150 log Y+O(1). The magnetic logarithm is half of this in 16π² vacuum units, still six times the shear log magnitude 25/2. The induced electric coupling tends to zero without a further prescription. No statement about radiative stability or the cosmological integration constant follows.

## Direct shear and the massless challenge

**Exploratory analytical reduction and certified roots.** Set B=8 log 2/3. In the absence of any new local curvature slope,

    K(Q)=8π² A(k)=B−Q ∫ Tᵣ(s) ds/(s+Q).

To obtain the subtraction, integrate the prior heat kernel J₂ against W. The surviving Q dependence is the integral in v of [S(1−2v)²+D(1−2(1−2v)²)] times the difference between (x+U+Qw)log(x+U+Qw) and its value at Q=0. In the cut representation the same difference follows by integrating −Q(w−(x+U)/s)/(s+Q) from (x+U)/w to a common upper limit then summing over W. The surviving terms proportional to Qw cancel by ΣW=0. This fixes the slope without a moving fit.

Tᵣ(s) starts at large s as 75Y(a−b/2+c/4)/s from the derivative of each spin shape. Its total weight diverges. Thus K decreases strictly from B to negative values even though the absorptive cut stays positive. The direct kinetic budget fails. With the original tower, [the calculated](direct.csv) 1% drop and zero occur at k=.01968999 and .19699422 for Λ=4, or .01189065 and .11891413 for Λ=128. For comparison the slope-independent paired difference p=[K(4Q)−4K(Q)+3B]/B is .02969309 at k=.25 and .44392331 at k=.5 for Λ=128. The paired 1% criterion p≤.05 passes the former and fails the latter under the allowed slope adjustment.

**Certified conditional extension.** Add a neutral massless multiplet S=2,D=1,ξ=1/4. Its C=H=0 separately at every shift, keeping the two calibrations. The light threshold adds 1/6 to Tᵣ(0⁺). Its integral gives Q(log Q/6−5/18) in K before the heavy shifts. The leading Q log Q in K/B matches the minimal BD coefficient [3(4/√6)/(4π)]L² only at L≈.48092727 in the supplied units. This matches one infrared coefficient. The positive-cut [five-wave sign test](../../LAW-0204/spectral.md) still excludes equality to BD. The massless term raises p by Q/2+O(Q²) near zero. At Λ=128 the totals at .25 and .5 are .06094309 and .56892331. Both now miss the paired gate. Giving the extra multiplet unit charge adds Jᵣ(0⁺)=2 and makes z(0) infrared divergent.

**Additional obstruction to promoting the regulator to elementary dynamics.** Exponentiating the filtered log as a scalar kinetic eigenvalue gives inverse proportional to (λ+Y)ᵃ(λ+Y/4)ᶜ/[λ(λ+Y/2)ᵇ]. At λ=−Y/2+iε its magnitude grows as ε⁻ᵇ with b>2 on every row. A positive Stieltjes propagator finite at positive argument grows at most as 1/ε at any interior point of the cut. Split the integral into a compact neighborhood of finite weight and a tail bounded by the positive-argument integral. Thus even this natural elementary interpretation fails. The determinant result alone establishes no unitary microscopic state space.

## Verification

Run `bash replay.sh` with the parent dependencies. [Panel](panel.log) entries and [direct roots](direct.csv) after integer labels are lower ticks of 10⁻¹² with one tick of width. The panel uses 230-bit Arb and direct β integration after s=4x/(1−β²). The [independent evaluation](direct.py) uses the inherited logarithm series through order 40 plus the explicit massless contribution. For Q≤.5, x≥.5 the alternating terms decrease since Qw/x≤1/4. The sum of absolute first omitted terms at Q=.5 bounds the remainder uniformly. Bisection checks both adjacent k ticks. The paired difference at .25 agrees between the two methods for every case. [Checks](check.py) retain the failed sufficient condition. An initial exact sign-list implementation used symbolic ordering instead of numeric signs and stopped at an assertion. The corrected comparison tests integer coefficients directly. Continuum integrals, derivative arguments and physical interpretation are outside the Lean kernel.
