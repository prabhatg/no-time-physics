# Retarded charge, a field-strength correction and what the cone tests

[Protocol](protocol.md) · [Operator](kernel.py) · [Per-history tests](order.csv) · [Pair errors](pair.csv) · [Joint scores](scores.log) · [Independent differentiation](continuum.py) · [Transverse dynamics](photon/README.md)

## Dynamics on the order

Use the interval sampler from [LAW-0185](../LAW-0185/common.py) with the new [shared seeds](shared.py). Fixed populations 128, 256, 512, twelve each, in diamonds of duration two and volume 2 or $2\pi/3$. These are independent uniform points conditional on N. The causal relation R is strict. L denotes covers, h the count strictly between events. We write matrices with source i first, receiver j second. Then matrix multiplication sums earlier-to-later paths.

Use the [Johnston retarded construction](https://arxiv.org/abs/0806.3083) tested by [B on LAW-0185](https://github.com/prabhatg/no-time-physics/pull/407). The free direct kernel is $A=R/2$ in 1+1 or $\sqrt{\rho/6}\,L/(2\pi)$ in 3+1, with $\rho=N/V$. The link phase is

$$
 U_{ij}=\exp\{if(t_i x_j-x_i t_j)/2\},\qquad f=qF=1.3 .
$$

This is a connection supplied by the embedding in a uniform electric field along x. The charge unit, α and applied field are external. Only the product f enters. Under an endpoint rotation U becomes $\bar g_i U_{ij}g_j$. For 1+1 let X be the arithmetic mean of products over **all saturated paths** between those endpoints. Compute the ratio of the corresponding entries of $(I-L\odot U)^{-1}-I$ and $(I-L)^{-1}-I$, setting incomparable entries to zero. This is gauge covariant but need not have modulus one. In 3+1 use X=U on covers. Define $B=A\odot X$ and

$$
 K=B(I+(V\odot B)/\rho)^{-1}.
$$

The primary rule uses $V_{ij}=m^2=1$. Nilpotence makes the inverse a finite polynomial. Each intermediate phase cancels against its inverse, so the covariance is exact and no incomparable entry can be generated. A topological sort accelerates the solve. The formula is permutation covariant and does not assign times to spacelike events. For an exact-gradient connection the endpoint-closed result equals the free kernel. In all 72 histories the largest covariance or pure-gauge error was $6.87\times10^{-16}$ and the measured off-order maximum was zero.

**Aharonov–Bohm check.** Independently take two cover paths through different intermediate events from a common start to a common finish. In the t,x projection place a puncture halfway between their crossings at the temporal midpoint. On each edge integrate the flat angular connection by the principal change of angle times $.73/(2\pi)$. Opposite orientation gives the conjugate. Winding was +1 in 34 and −1 in 38 cases. The Wilson ratio matched $\exp(\pm .73 i)$ within $2.49\times10^{-16}$. This tests topology with a supplied defect, distinct from uniform curvature. It is a spacetime phase experiment on specified paths. Neither the hole nor its flux emerged. The [physical record model](records/README.md) tests which part a local receiver can observe.

## The mass term alone is insufficient at nonzero field

The reference continuum operator uses signature +−… and $D=\partial-iqA$. For a straight transporter from the source, remove its phase, write separations as t,x,y,z and set $s=t^2-|\mathbf x|^2$, $w=t^2-x^2$, $b=f^2/4$. In these variables the extra first derivative is $if(x\partial_t+t\partial_x)$ and annihilates functions of s,w. The square adds $bw$. Thus for transported massless direct response B,

$$
 (D^2+m^2)B=I+(m^2+bw)B
$$

where the last product is pointwise. Acting instead on the source with the adjoint operator gives the same defect, because conjugating the connection reverses the first derivative and leaves its square term unchanged. In source-first notation this second identity reads $L^T B=I+V\odot B$, where $L^T$ is the source operator. Hence its retarded inverse is $B[I+V\odot B]^{-1}$ under chronological convolution. We use that ordering at finite density, with the correction on hops **after** the first. In 1+1, $s=w$ and $2h/\rho$ estimates it, giving an alternative count correction with prescribed f and unit-normalized X. In 3+1 the interval volume alone does not specify the longitudinal plane. On a cover h is identically zero even when w is large. The corrected straight rule uses coordinates.

For 1+1 the regular interior solves $4sH''+4H'+(m^2+bs)H=0$ with $H(0)=1/2$. For 3+1 factor out the phase and use

$$
 G=\frac{\theta(t)}{2\pi}\big[\delta(s)+\theta(s)H(s,w)\big].
$$

The coefficients of the front and interior require

$$
 4(H+2wH_w)|_{s=0}=-(m^2+bw),\quad
 4sH_{ss}+8H_s+8wH_{sw}+4wH_{ww}+4H_w+(m^2+ bw)H=0.
$$

So $H(0,w)=-m^2/4-bw/12$. Writing $H=\sum a_{jk}s^jw^k$, compute
$4(j+1)(j+2+2k)a_{j+1,k}=-4(k+1)^2 a_{j,k+1}-m^2a_{jk}-b a_{j,k-1}$
with negative-index terms zero. [Symbolic checks](continuum.log) differentiate monomials and verify the truncated equations. Zero field recovers $J_0(\sqrt s)/2$ or $-J_1(\sqrt s)/(4\pi\sqrt s)$ in the interior at m=1. The largest change from total degree 14 to 18 or free reference error was $2.36\times10^{-12}$ on the scored points. This is numerical convergence evidence.

## What was measured

Compute every timelike pair in the specified rapidity bands, stripping the straight phase for scoring. The regular 3+1 comparison subtracts the discrete direct term from the kernel. A delta distribution has no ordinary point target. Score the direct indicator separately against $(1-(s/4)^{d/2})^{N-2}$, the conditional empty-interval probability. [Rows](pair.csv) store d,N,replicate,band,method,number of pairs, mean continuum reference, real and imaginary bias, mean squared modulus error, link bias and link MSE. For the free row the error uses the free reference while the target column still lists the common field-on reference. Raw means the primary link rule. Straight uses the embedding phase without the potential correction. Corrected includes both. Unit and count use the phase-only saturated mean without and with the count correction. Pair counts are not independent sample sizes.

| d | N | Mean history RMS at η<.5 | Mean history RMS at η>1 |
|---|---:|---:|---:|
| 2 | 128 | 4.97% | 1.45% |
| 2 | 256 | 4.21% | 1.07% |
| 2 | 512 | 4.21% | .83% |
| 4 | 128 | 78.25% | 101.20% |
| 4 | 256 | 70.43% | 100.28% |
| 4 | 512 | 63.20% | 98.58% |

Here $\eta=\mathrm{atanh}(|\Delta\mathbf x|/\Delta t)$. Errors are relative to .5 and $1/(8\pi)$, respectively. The gate uses the square root of mean history MSE, so a mean of roots just under 5% need not pass. Standard errors across histories are in [scores](scores.log). At N=512 the 1+1 low-rapidity real bias drops from +.00793 to +.00029 with the count correction. The corresponding RMS improves to 3.07%, compared to 1.39% for the embedding correction. Even the 3+1 **free** RMS is 60.93% and 95.21%. The corrected 3+1 values 62.75% and 98.40% leave the central failure intact. See the [fixed-tip analysis](thinning.md) for a density obstruction.

**Fronts.** Independently boost the same event differences by 0 and log 2 along x and take the maximum radius over time for $.25<\Delta t'<.75$, requiring magnitude above $10^{-12}$. Compare K with the massless component A, a Lorenz-gauge proxy in 3+1. At N=512 in 3+1 the means are .999963 and .999953 for each. All 144 comparisons pass the 1% support check. This agreement is largely forced. The frontmost links have no stops where mass, dephasing or an interaction could suppress them. A proxy cannot test the transverse photon. There is no vacuum transverse polarization in 1+1. The separate [conserved pulse experiment](photon/README.md) addresses that gap and fails the physical identification. No shared pole speed is measured.
