# Does a weak metric change preserve a coherent relative phase?

**REFUTED in the sampled regime.** Averaging a four-layer generator over uniform suborders can almost restore visibility. Every case that also passed the frozen noise screen strongly underestimated the curvature response. There is a stronger fixed-size obstruction to a differentiable influence functional. Even for a smooth metric coupling, flipping a discrete order relation can give a finite phase jump. The visibility loss in the shared quantile model is linear in the *absolute* perturbation for sufficiently small perturbations at fixed count.

## What is compared

**CONDITIONAL.** Use the LAW-0173 phase of two symmetric gate channels at fixed N. Let $N_n$ count pairs with n interior events, $w=(1,-9,16,-8,0,\ldots)$, $W=\sum w_nN_n$ and $c=4/\sqrt6$. The measured relative phase here is perturbed minus flat, $\Delta S=c(W_{\rm flat}-W_{\rm pert})$. Swapping branches conjugates the coherence. The controller reference and the pairing of samples across branches are additional inputs. This test does not specify the gravitational path measure.

**VERIFIED normalization.** On the diamond $|t|+r<1$ in 3+1 dimensions choose $g_{\mu\nu}=\Omega^2\eta_{\mu\nu}$ in signature −+++, with

$$
\Omega^4=1+\epsilon h,\quad h=f(t)g(r),\quad f=(1-t^2/T^2)_+^4,\quad
g=(1-z)_+^3(1-11z/3),\quad z=r^2/R^2 .
$$

$T=.50$, $R=.49$. The subscript means positive part. The perturbation vanishes on a neighborhood of the null boundary and joint. The integral of $r^2g(r)$ from 0 to r equals $r^3(1-z)_+^4/3$. Thus every slice retains its integrated **four-volume weight**. This need not hold for intrinsic three-volume. Both histories have $V=2\pi/3$, $\ell=(V/N)^{1/4}$. Conformal order is unchanged in the same coordinates. Counting the same coordinate points on both branches would fail to sample the physical volume.

**VERIFIED benchmark.** In the proposed continuum limit the difference in $\int\sqrt{-g} R/(2\ell^2)$ is
$$\Delta S_{\rm EH}={3\over\ell^2}\int[(\partial_r\Omega)^2-(\partial_t\Omega)^2]d^4x .$$
This uses $R=-6\Omega^{-3}\Box\Omega$ and one integration by parts. The first variation vanishes. [Exact polynomial check](variation.py) gives the leading coefficient $.02911830652\pi/\ell^2$ of $\epsilon^2$. [Quadrature](test.py) compares 64 and 96 Gauss nodes per dimension. At .30 and .03 the target times $\ell^2$ is .00762715 and .0000816400. Null boundary contributions local in the metric and its derivatives cancel. Long causal intervals spanning the support can still sample the boundary. The finite diamond is a severe test of a bulk law.

## Thinning at fixed count

**VERIFIED identity.** For each size k choose every k-suborder uniformly, with no preferred frame. Average the generators and multiply by $\sqrt{N/k}$. The coarse spacing is $\ell_k=\ell (N/k)^{1/4}$. A scalar stencil normalized by $\ell_k^{-2}$ integrated with the parent Einstein coefficient requires exactly the multiplier $\ell_k^2/\ell^2$. Equivalently choose a root uniformly, keep it and take k−1 other points without replacement. Conditional on a pair being kept, its interior population J is hypergeometric. Then

$$
\bar S_k=c\sqrt{k/N}\left[N-\frac{k-1}{N-1}\sum_n N_n E[w_J|n]\right],
\qquad
E[w_J|n]=\sum_{j=0}^3 w_j{\binom n j\binom{N-2-n}{k-2-j}\over\binom{N-2}{k-2}} .
$$

[Exhaustive check](test.py) at (8,5) on a chain. This is the calibration from the bulk scalar kinetic coefficient, with no finite-size refit. See [the four-layer scalar operator](https://arxiv.org/abs/1001.2725). Marginally each k-subset is itself a k-point sprinkling, so the mean exactly equals the scaled mean at k. At fixed k merely increasing N cannot remove a mean bias relative to a target proportional to $\sqrt N$. The curvature scale must also be resolved at k. This change of dynamics averages **before** exponentiation. A random unobserved suborder sampled after choosing the history generally gives a different visibility.

## Coupling test

**CONDITIONAL.** Uniform samples in the flat diamond supply times, directions and radial quantiles. Invert $q^3[1+\epsilon f(t)(1-q^2/R^2)_+^4]=r^3$ for the perturbed radius q. The derivative is $3q^2(1+\epsilon h)>0$ away from zero. The rotated alternative first turns every direction about a fixed axis by $\epsilon f(t)(1-z)_+^4$ without changing the marginal sample law. Both choices couple equal histories identically. Either construction yields a positive semidefinite kernel $E[U(\epsilon_1)\overline{U(\epsilon_2)}]$ for scalar unit phases on the joint random seed. This alone imposes no retarded source response. Independent branch draws fail even equal-history normalization and are a negative control.

**VERIFIED finite samples.** Each row uses 256 draws, with reused seeds across perturbations and thinning choices. The table shows the mean phase difference in radians with empirical standard error, its sample SD, and modulus of the mean unit phasor. At N=384, $\epsilon=.30$, the continuum target is +.103276. [All cases, complex errors and zeros](score.log) · [raw phase differences](phase.dat).

| Coupling | k | Mean ± SE | SD | Visibility |
|---|---:|---:|---:|---:|
| Common | 384 | 16.22 ± 15.13 | 242.14 | .0779 |
| Common | 96 | −.303 ± .281 | 4.49 | .0885 |
| Common | 24 | .01483 ± .01828 | .293 | .9585 |
| Common | 8 | .01091 ± .00142 | .0227 | .99974 |
| Rotated | 8 | .01041 ± .00217 | .0348 | .99940 |
| Independent | 8 | −.131 ± .114 | 1.82 | .1911 |

**VERIFIED controls.** One-shot SD below target and visibility above .5 occur only at k=8 for the two N=384 paired cases and the common N=128 case at .30. The latter has mean .00913 ± .00251 versus .05963. All three means miss by over two empirical standard errors. At .03 none passes. At N=384, k=384 and .03 the common pairing leaves 116 phases unchanged and visibility .4213, the rotated leaves 40 unchanged and visibility .1389. Their marginal phases have identical theoretical distributions. Rotating the entire sample rigidly preserves every relation. The independent equal-history visibility at full size is .0472 at N=384, compared with exactly one for common seeds. No deleted draws. No claim of confidence coverage from two standard errors, especially in rare-switch regimes.

## A finite-order cusp

**VERIFIED analytical obstruction for the two shared transports.** At fixed finite N and $2\le k\le N$ let $F(\epsilon)=E\exp(i\Delta\bar S_k)$. All coordinates move by $O(|\epsilon|)$ and the time labels are unchanged. A changed relation needs a flat pair in an $O(|\epsilon|)$ shell of null separation. Its probability is at most a constant times the shell thickness by bounded coordinate volume. A union bound gives $1-F=O(|\epsilon|)$.

For a matching lower bound, place one endpoint at time zero and radius .20, the second at time .36 and radius .56 along the same ray, on the first point's light cone. The first radius has nonzero velocity $-r f(t)(1-z)^4/3$ at zero coupling. The second is fixed. Extra rotation has zero first-order radial projection at this pair. This transverse crossing persists in a neighborhood. A shell on the appropriate side of that surface of probability at least $C|\epsilon|$ flips the relation. Place the other N−2 points in disjoint small boxes near the opposite ray around time zero, spacelike to both and each other. For every finite N this has strictly positive probability independent of ε. The change is a lone link of magnitude
$$|\Delta\bar S_k|=c\sqrt{k/N}(k-1)/(N-1)\in(0,2\pi).$$
Thus $1-\Re F$ has a linear lower bound by positivity of $1-\cos$. Since $\Im F=O(|\epsilon|)$, **$1-|F|=\Theta(|\epsilon|)$**. The phase variance has the same order. The coefficient need not be uniform in N. A closed-time-path expansion with regular quadratic noise around zero is impossible for this fixed-size ensemble. Smoothness of the mean action does not guarantee smoothness of its coherent response.

**VERIFIED broader control.** Even without choosing a coupling, the change in probability for a given ordered pair to be related has derivative
$$
{1\over V}\int h(x)\,{[(1+t)^2-r^2]^2+[(1-t)^2-r^2]^2\over16}\,d^4x
=9.2243370661\times10^{-5}.
$$
The bracket divided by 16 sums the past and future interval volume fractions. Differentiating both endpoint densities supplies the two terms. [Exact check](variation.log). This bounds the probability of at least one changed relation below by a positive constant times $|\epsilon|$ for any coupling of labelled samples. It does not force a phase jump under arbitrary collective recoupling.

**UNRESOLVED.** A simultaneous continuum, weak-source and smoothing limit could differ. The coupling of two histories, stress response, boundaries, tensor excitations and actual apparatus remain independent problems. Run bash replay.sh with the parent environment. [Frozen plan](protocol.md) · [post-score extension](supplement.md).
