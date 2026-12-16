# Exact null pairs require compensation

[Initial forecast](plan.md) · [First moment extension](follow.md) · [Gap extension](gap.md) · [Lean](Cov.lean) · [Certificates](check.log) · [Replay](replay.sh)

**Independent mathematical challenge.** Adding an unbalanced null sheet to the Poisson pair law gives negative variance. For a finite signed radial correction there is a necessary cancellation, and at compact radial support its first signed moment must be nonpositive. Symmetric or purely timelike subtractions can pass every count-covariance test. A separate bound applies directly to a process with an invariant gap even if the total radial excess is infinite. These statements concern the raw site process. Transport labels, one-sided causal response and positivity of a quantum spectral measure are distinct questions.

## A local test for the ambient candidate

In flat (+---) coordinates write σ=t²−|x|² and D_s=δ(σ−s)d⁴x, using both time signs. Let n>0 denote intensity and d≥0 the **ordered** pair coefficient in d⁴x d D₀(dy−x), with the origin excluded. Thus the Palm coefficient for all future null neighbors is d/n with the sheet restricted to positive time. Do not substitute the coefficient for a marked subset without accounting for omitted pairs. Assume stationary locally finite second moments and no distinct pairs with 0<|σ|<G. In the stated conformal chart with 1≤b≤2 and integral pair products one may take G=1/2.

Use a cylinder with time range [−T,T] and spatial ball of radius R, 0<T≤R<√G/2. All differences have |σ|<G. A test f on that cylinder has variance

    n ∫ f² + d ∫ (f ⋆ f)(x) D₀(dx) − n²(∫ f)²,

where ⋆ denotes autocorrelation. For the odd weight sign(t) the last term vanishes. On a null displacement with |t|=uT the temporal overlap divided by 2T is 1−3u/2 for u≤1, u/2−1 for 1≤u≤2, and zero thereafter. These follow by subtracting opposite-sign portions of the overlap. The spatial overlap relative to ball volume is 1−3xu/4+x³u³/16 with x=T/R, by adding the volumes of the two spherical caps of height R−uT/2. The two-sheet radial element is 4πT²u du. Integrating the product with u gives −x³/16+3x/8−1/3, checked by [exact integration](check.py). At x=2/3, the product of this and x² is −11/243.

For the flat weight one and T=R the temporal overlap is 1−u/2, the radial integral without 4πT² is 7/30 ([Cov.cylinderMean](Cov.lean)) and the cylinder volume is 8πR⁴/3. Divide each variance by n times the volume and take the limit R↑√G/2. With z=πdG/n and v=πnG² these tests give

    0 ≤ 1 − 11z/243,      0 ≤ 1 + 7z/30 − v/6.

[Cov.cylinder](Cov.lean) and [Arb](check.log) give **dG/n ≤ 7.031755 and nG² ≤ 11.754316** (rounded out). The geometry and covariance reduction are analytical. These necessary bounds leave realizability open.

## Large windows probe the total radial excess

In this part assume the covariance of the stationary count field has the form

    C = n δ₄ + ∫ D_s ν(ds),        ν = d δ₀ + h.

Here the uniform pair baseline n²d⁴x has been subtracted and h is a finite signed measure in **squared separation** without an atom at zero. There is no finite spacetime variation assumption at infinity. The covariance formula acts on the autocorrelation of any unit L² real Schwartz test. Compact truncations converge because the displayed measures are tempered with polynomial variation bounds. No finiteness claim for h is made for the ambient candidate.

Take two Gaussian tests with temporal width R. The even test is proportional to exp[−(t²+|x|²)/(2R²)], and the odd one to t exp[−(t²+|x|²/3)/(2R²)]. Their normalized autocorrelations are

    E_R=exp[−(t²+|x|²)/(4R²)],
    O_R=(1−t²/(2R²)) exp[−(t²+|x|²/3)/(4R²)].

The sheet response of either autocorrelation at s, divided by R², is the response at s/R² with R=1. It is uniformly bounded and continuous at zero. Indeed for radial functions A even in t,

    D_s(A)=4π ∫₀^∞ √((t²−s)₊) A(t,√((t²−s)₊)) dt.

At unit width, the radius times its Gaussian is uniformly bounded and the remaining temporal factor is integrable. At s=0 the scaled responses are 4π and −3π, using u=t²/2 and [Cov.odd](Cov.lean) for the second integral. [Cov.necessary](Cov.lean) takes the resulting dominated limit under the integral, including the vanishing n/R² contact. [Cov.screen](Cov.lean) combines the two signs. Thus

    d + ∫ dh = 0.

A bare sheet violates positivity already at R=2 for n=1,d=1/20. The odd variance is −.88495… by Arb. A nonzero d needs compensation, even if its physical action on probes has arbitrarily small weights.

## The next term separates time from space

**Analytical.** If ν is compactly supported and has total mass zero, the even variance is

    n − 2π log R ∫ s ν(ds) + O(1).

To see this, write D_s(E_R) as 4π exp(s/(4R²)) times the integral of √((t²−s)₊) exp(−t²/(2R²)) over t>0. Uniformly on fixed bounded s the prefactor correction costs O(1) after integration. For t above a fixed large threshold the square root is t−s/(2t)+O(t⁻³). The leading integral is R². The reciprocal term integrates to log R+O(1) by cutting at R and scaling the tail. The bounded initial range costs O(1). Positivity therefore requires ∫s ν(ds)≤0 ([Cov.moment](Cov.lean) handles the sign). A deficit confined to negative s cannot balance a positive null sheet in this compact class.

For a finite witness take n=1, d=1/20, h=−d ds on [−1,0]. For 0≤a≤1 and R≥1,

    D_{−a}(E_R)−4πR² ≥ 4πa [exp(−3/4) log R/(√2+1) − 1/4].

Use √(t²+a)−t ≥ a/[(√2+1)t] on [1,R] and exp(−a/(4R²))≥1−a/(4R²) in the leading term. At R=exp(20) the variance is at most −.15083… by [Arb](check.log).

## Two constructive covariance rivals

**Analytical Fourier bound, with certified constants.** Keep n=1 and d=1/20. Set h=−d ds/2 on [−1,1] for the symmetric control, or h=−d ds on [0,1] for the timelike control. Both have a nonnegative factorial pair measure after restoring the baseline. Put φ(v)=∫exp(−ivs)ν(ds) and use the unnormalized forward Fourier transform exp(−ik·x). For the symmetric case φ/d=1−sin(v)/v. The timelike case adds i(1−cos v)/v. Invert ν first on ε<|v|<M. This cuts off an auxiliary Fourier parameter, not a spacetime direction. Gaussian integration of exp(ivσ) gives the multiplier

    −i sign(v) π² exp(−ik²/(4v))/v².

Indeed time gives phase exp(i sign(v)π/4) and each space coordinate its conjugate, by first inserting a positive Euclidean Gaussian damping and then sending it to zero. On the cut interval the convergence is dominated against Schwartz tests. As ε↓0 and M↑∞, the real-space distributions converge to the desired shell integral because the test pairing with exp(ivσ) is bounded near zero and O(v⁻²) at infinity by the same Fourier formula. Equivalently the continuous shell pairing has an integrable Fourier transform, so one-dimensional inversion applies.

Combining the signs of v and putting a=k²/4 gives the excess multiplier on the cut interval as πd times the integral of

    −(1−sin(v)/v) sin(a/v)/v²  +  (1−cos v) cos(a/v)/v³,

with the second term only in the timelike case. The absolute integral of the first is at most 1/6+3/2=5/3 by separating v≤1 from the tail. In the second term v≥1 costs at most one in absolute value. Below one subtract cos(a/v)/(2v), with absolute remainder integral ≤1/48 by Taylor's bound. The subtracted integral is bounded below by −3/2 on **any** cut interval. For a≠0 substitute u=|a|/v. Below u=1 the cosine is positive. On any subinterval of [1,∞) integration by parts bounds the absolute integral of cos(u)/u by three. For a=0 the integrand is nonnegative. Thus the cut multipliers including the unit contact are bounded below uniformly by

    symmetric      1−πd·5/3 > .7382,
    timelike       1−πd·(5/3+1+1/48+3/2) > .3422.

Integrate against the nonnegative squared Fourier amplitude divided by (2π)⁴ ([Cov.sufficient](Cov.lean)) and pass to the distributional limit. The lower bounds hold for all unit tests, with no dependence on ultraviolet resolution. Bounded-window indicators follow by compactly supported L² approximation because the covariance is locally finite in variation and autocorrelations converge uniformly. Even the integer-count floor Var N≥fractional_part(E N)(1−fractional_part(E N)) is respected in every window. For means below one use factorial pair positivity. For larger means the spectral bound exceeds 1/4 times the volume. [Z3](check.py) checks these floor implications and the one-sided sign controls.

This constructs **pair data only**. Consistency of higher joint probabilities, an ergodic realization, the active gravitational kernel, a positive-energy quantum state and a thermodynamic arrow require separate evidence. Both temporal and spatial window sizes and the Lorentz metric are supplied. A fundamental metric remains possible. The observer can count events in the two halves of each cylinder with external support and compare their difference across repeated preparations. The Gaussian tests are ideal limits requiring background temporal and spatial weights. No empirical counts are used.
