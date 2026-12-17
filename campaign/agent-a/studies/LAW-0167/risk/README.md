# Can the noise law predict which side of −1 is observed?

**CONDITIONAL scope.** This independent mathematical audit takes the [proposed stochastic law](../protocol.md) as input. It uses different mathematics from a forward redshift simulation. [Local forecast](protocol.md) · [additional screen](additional.md). The observation needed for a realization test is an ensemble of independent histories or a justified surrogate. We do not have that ensemble. All probabilities below are model frequencies.

## A reverse clock and its finite-window test

**VERIFIED.** Write $D(x)=A B(x)/(3x)$ for standard Brownian action B, positive fixed A and $x=H_*^4 V$. Choose a deterministic reference volume $x_0$. Going toward the past put
$$
s=x_0/x,\qquad Z(s)=3\sqrt{x_0}D(x_0/s)/A .
$$
The process is centered Gaussian with covariance $st\min(1/s,1/t)=\min(s,t)$. Hence Z is standard Brownian motion on any positive interval. This is the time-inversion identity. In particular, conditional on any initial density at fixed $x_0$, past density increments on disjoint reciprocal-volume bins are independent normals with variance $A^2\Delta(1/x)/9$. The sign of each increment is fair. This simplification does **not** hold automatically on a redshift grid chosen by the same random expansion.

**CONDITIONAL observable.** At positive density endpoints the effective conserved-fluid secant is
$$
1+w_{ij}=\frac{\ln(D_j/D_i)}{3\ln[(1+z_j)/(1+z_i)]}\, .
$$
For monotonically increasing lookback this has the sign of the density increment. A (+,−) maximum gives a low-bin value above −1 and a higher-bin value below. Brownian paths have no ordinary instantaneous derivative. A secant that bridges negative intermediate D may fail a continuous-fluid interpretation. A varying vacuum with pressure exactly −ρ and separately conserved matter violates the Einstein continuity constraint. These are kinematic observations conditional on a closure, without a microphysical pressure law.

**VERIFIED selection effects.** Fix s=1,2,3. Among histories initially positive, each raw sign pair has probability 1/4. The table entries are joint probabilities with the specified screen, still per initially positive history. An initial sign screen alone keeps half the unconditioned histories.

| D screen | ++ | +− | −+ | −− | Rejected | +− among passes |
|---|---:|---:|---:|---:|---:|---:|
| At all three endpoints | .250000 | .195913 | .125000 | .054087 | .375000 | .313461 |
| Throughout [1,3] | .172211 | .133482 | .060068 | .026065 | .608173 | .340665 |

**VERIFIED derivation.** Let φ be standard normal density. The absorbed Brownian transition kernel between positive x,y in one unit is $\varphi(y-x)-\varphi(y+x)$ by [reflection](https://www.stat.uchicago.edu/~lalley/Courses/312/BrownianMotion312.pdf). For continuous positivity expand both transitions. For $(b,c)\in\{\pm1\}^2$ sum probabilities for positive ordered triples $(Z_1,bZ_2,cZ_3)$ with weight 2c. For endpoint positivity alone use just $(1,1)$ with weight 2. Each ordering uses three positive forms, the smallest value and its two successive gaps. For a centered nondegenerate trivariate Gaussian their positive orthant has probability $1/8+\sum_{i<j}\arcsin(r_{ij})/(4\pi)$. Expand the three sign indicators, use central symmetry for odd moments and the angular area of two intersecting half-planes for pair moments. The independent checks are endpoint survival $5/8$ from the original three correlations and continuous survival $2\arcsin(1/\sqrt3)/\pi$ by reflection on [1,3]. [Rational intervals](probability.log).

## A fixed-background screen at the actual survey redshifts

**VERIFIED conditional prediction.** Anchor $D_0=.69991$ exactly on the stipulated deterministic volume geometry. For $z=(0,.510,.934)$, write $u_i=1/x_i$, $\sigma_i=A\sqrt{u_i-u_{i-1}}/3$, $r=\sigma_1/\sigma_2$, $h=D_0/\sigma_2$, $l=h/\sqrt{1+r^2}$. With Φ the standard normal CDF, the joint probability of three positive endpoints and a maximum is
$$
P(D_1>D_0,\ 0<D_2<D_1)
=\int_0^\infty\varphi(t)[\Phi(h+rt)-1/2]\,dt
=\frac{\arctan r}{2\pi}+\int_0^l\varphi(y)\Phi(-ry)\,dy.
$$
At h=0 use the planar wedge angle. Differentiate in h and complete the square to obtain the second integral. A separate event, positivity throughout the interval, has probability $2\Phi(l)-1$ by reflection. No rejection on total density, late-distance fit or survival outside these windows is imposed.

| A | Endpoint maximum | Continuously positive |
|---|---:|---:|
| 1 | [.113217, .113246] | [.129349, .129372] |
| 1/2 | [.141249, .141285] | [.255322, .255364] |
| .08π | [.185898, .185948] | [.482944, .483014] |
| .16π | [.140971, .141007] | [.254020, .254062] |

**VERIFIED numerical bounds.** With $g(a)=(.00009+.3a+.69991a^4)^{-1/2}$, the dimensionless cone volume ending at scale factor b is $4\pi/3$ times the integral of $a^4g(a)(\int_a^b g)^3$ from 0 to b. Both g and the inner integral decrease. [cones.py](cones.py) integrates $a^4$ exactly on each cell, sandwiches the other factors by endpoints and bounds reciprocal square roots by integer squaring. The upper integral sum follows from the lower right sum by replacing the terminal weight with the initial one and rounding up. Gaussian integrals use odd/even Taylor bounds on the nonnegative exponential factor $e^{-y^2/2}$ through degrees 15 and 16 in $y^2/2$. For $0\le y\le2$ even the lower polynomial is positive by the remainder bound. Integrate their products as polynomials, then subtract with the bounds reversed. [Enclosures at 8192 and 65536 cells](cones.log).

**REFUTED preliminary sign.** An initial implementation used Φ(+ry), predicting .11561 for A=1. [Direct quadrature](check_optional.py) of the original integral gave .11323. Completing the square places the Gaussian center on the negative side. Correcting that sign brings all four enclosures into agreement. A preliminary scalar-versus-interval type exception was corrected before scoring. The optional SciPy 1.17 diagnostic [values](check_optional.log) are independent floating-point checks. Only the rational scripts enter the certificate.

## A rival matching every two-epoch distribution

**VERIFIED counterexample.** A frozen constant D has no peak. A coherent process $Z(s)=\sqrt s\,G$ with one standard normal G matches every one-epoch distribution and also has no peak. Even the entire two-epoch family is insufficient without stronger assumptions. Construct an alternative as follows.

1. Retain the Brownian law of the four separators at s=.5,1.5,2.5,3.5. Conditional on them, the original three midpoints $x,y,z$ are independent normals of variance 1/4 and means the adjacent endpoint averages.
2. If all four separators are in $[0,L]$, $L=1/2$, add to the conditional joint midpoint density on $[0,L]^3$ the term $f(x/L)g(y/L)f(z/L)/10$. Here f is +1 on the first half and −1 on the second, and g is +1 on the middle half and −1 outside it within the unit interval. Elsewhere leave the law unchanged. Every factor integrates to zero. The original density there is at least $(2/\pi)^{3/2}e^{-3/2}>1/10$. Thus this defines a probability law preserving all two-midpoint marginals.
3. Refill each half-interval by the usual independent conditional Brownian bridge, and retain the ordinary exterior process given its boundary values. Any pair of path samples depends on at most two changed midpoints conditional on the separators. Hence **every** one- and two-time law agrees.
4. For the endpoint maximum integrate over $0<x,z<y<L$. With $t=y/L$ the signed unit integral is $\int_0^1g(t)\min(t,1-t)^2dt=1/16$. The probability of the separator box is at least $\sqrt2 e^{-5/8}/[16(2\pi)^2]>1/900$ by its Gaussian density. Thus the shift given $Z_1>0$ is greater than $2L^3/(10\cdot16\cdot900)=1/576000$.

**CONDITIONAL interpretation.** The rival pays for a distinguished interval and non-Markov correlations. It is a mathematical challenge to inference from pair data. Independent increments or full joint Gaussianity exclude it. A measured three-window excess relative to the Gaussian formula would probe this extra assumption. The construction does not provide a causal stress tensor.

**UNRESOLVED physical transfer.** Positive D is stronger than positive total density. The tests above separate sign selection from dynamical survival. They require a prescribed spatial extension and volume clock. They cannot substitute for the causal feedback calculation or a likelihood of the observed Universe. Time and distance remain open.

**VERIFIED replay.** Run bash risk/replay.sh from the enclosing study with Python 3.12 and z3-solver 4.15.4. [probability.py](probability.py) uses Machin π, integer square-root bounds, alternating arctangent sums and rational Gaussian cone geometry. The six Z3 checks cover the polynomial parts of time inversion, increment covariance, the canonical exclusion, the density bound, signed integral arithmetic and square completion. Probabilistic arguments are analytical. The separate cone evaluator shares only the parent's interval primitives.
