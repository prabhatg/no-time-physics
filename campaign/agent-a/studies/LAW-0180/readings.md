# Reading field recoil from matter alone

## Two routes to the same site

Use an even torus L≥8. Prepare g at the origin in its ground cloud. Count every launch including all spins, final orbitals and vibrations. There are two ways to reach x+y in two positive steps. Their Wilson displacements differ by exactly a closed square, because the uniform subtractions cancel. The spin products differ by a minus sign. For the equal-link commuting control they agree. The vacuum mean of the relative displacement is
$$
 V_e=\exp[-e^2\sum_{k,\lambda}|q_x A_{\lambda y}-q_y A_{\lambda x}|^2/(4\omega_\lambda L^3)] .
$$
This is exactly the previous paired-rail visibility in the Gaussian state, now in the coefficient of a **site count**. It equals .29938455 for e=1 and .008034 approximately for e=2 on 64³. Let b be the hopping norm and a the first-step norm on g. The full model uses $(a,b)=(1/2,1)$, the projected model $(1/4,1/4)$. At the earliest order
$$
 P_{x+y}=(ab)^2 t^4 (1\mp V_e)/2+O(t^5),\qquad
 P_{2x}=(ab)^2t^4/4+O(t^5).
$$
Thus $1-P_{x+y}/(2P_{2x})$ extrapolates to the visibility for the spin rule without a phase port. A neutral particle cancels at this order. Reversing both charges leaves V unchanged. The two Hamiltonians differ in the leading rate by **64**. A second projection onto g at detection would change this prediction.

**Finite time.** For the vacuum-subtracted free Hamiltonian the initial state has energy zero. An instantaneous one-step or two-step state has field work at most 1.5 or 3, since the raw two-step straight work is 3 and the turn costs 2.5. The energy variance is ≤4 times work by the coherent spectrum. Use
$$
 n_j=\sqrt{w_j^2+4w_j}+d,\quad (w_1,w_2)=(1.5,3),\qquad
 d=\sqrt6\ {\rm(full)},\quad d=0\ {\rm(projected)}.
$$
For each route the two free intervals after its steps give norm errors bounded by interval length times the corresponding $n_j$. Integrating each interval over the ordered simplex gives $t^3/6$. Odd orders cannot reach this sublattice. For both paths together the amplitude error is bounded by
$$
 \epsilon=ab t^3(n_1+n_2)/3+(6bt)^4\cosh(6bt)/24.
$$
Use this conservative bound even for the single straight path. Clip the lower norm at zero before squaring. [Scores and failed separations](diagonal.log) use the numerical V with analytical moment and tail bounds. At L=64, t=.01 the full spin probability lies in $[7.28,10.37]\,10^{-10}$ against $[14.21,18.41]\,10^{-10}$ for commuting links, rounded outward. Even one spin arrival with 95% probability may require budgeting 4.12 billion independent launches by the lower bound. Discriminating rates needs more. At .03 the full brackets overlap, while the projected brackets still separate. Neither separates at .1. The controlled one-bond [inelastic discriminator](transport/README.md) needs full vibration readout but gives much larger probabilities. These costs preclude interpreting the calculations as observations.

## Extended field readout

Independently prescribe one +y Wilson transfer between two parked charge sectors, then let the medium evolve. This is a transfer function of an externally implemented operation. It is not the probability-one motion of a free particle. Measure the time derivative of xy circulation with sign defined by $i(q_x A_y-q_y A_x)$ on the same two-slab receiver. For a width W average centered y,z offsets and first coordinates x and x+1. With $F=\cos(k_x/2)\prod_{j=y,z}\sin(W k_j/2)/(W\sin(k_j/2))$ and $D=q_x A_y-q_y A_x$, the mean is
$$
 -e L^{-3}\sum F\sin((x+1)k_x) D A_y\cos(\omega t).
$$
The half-link source and loop centers account for the phase. The vacuum variance is $L^{-3}\sum F^2 D^2\omega/2$. Vacuum alone gives zero mean, and −e reverses the sign. The [calculation](receiver.py) also repeats the whole-square input, recovering .01244687 in absolute value at t=12 for x=6, W=5.

**Finite resolution.** On sides 32 and 64 all eight odd widths 1–15 at x=6 pass early magnitude below $10^{-7}$ through t=2 and delayed magnitude at least .001 at 12. At x=7 only widths 1–7 pass. Widening dilutes the later signal. The smallest passing footprint here is **two loops**. At side 64 the previous 50-loop aperture (W=5) has early envelope below $1.82\,10^{-9}$ and delayed mean −.00450542 at x=6, against −.00239063 at x=7. With .1 independent instrument RMS after averaging, combined RMS .243946 gives $5.96\,10^{12}$ launches for one standard error of $10^{-7}$ or $2.39\,10^{13}$ total for two equal independent samples. These are sensitivity budgets. The .001 and early gates concern ensemble means. The reported largest samples from 8 to 20 do not locate a wavefront.

**Envelope method.** By Cauchy the absolute sum of coefficients is ≤$\sqrt{3\cdot9}<9$ from link and square raw norms. Use the cosine series through degree 48 at four equally spaced points per .001 interval. Cubic Bernstein coefficients enclose the interpolant. The fourth derivative bound gives error ≤$9\cdot4^4(.001)^4/24$. The interpolation transform amplifies sample truncation by at most six, giving the additional $54\cdot8^{50}/50!$ in the code. These are analytic truncation bounds with floating evaluation, without a directed-rounding certificate. A finite nonzero cosine series cannot have an exact early silent interval. The ideal source, stopping rule, aperture, amplifier, actuator and energy store remain supplied.

The [earlier paired work](../LAW-0179/readings.md) remains 12.25824 J and the controlled source recoil 5.98502 J for the original protocol in the empty-defect sector. The new hop instead leaves .97900944 J above the final static minimum on 64³, plus 2 J of internal excitation for a full corner launch. Neither apparatus has a derived closed gravitational energy tensor. The earlier rail and heat diagnostics are controls, never additional terms to add indiscriminately to a single hop.
