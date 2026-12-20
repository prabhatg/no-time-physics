# What survives in a common finite probe?

[Registration](bridge-plan.md) · [Arb arithmetic](bridge.py) · [Bounds](bridge.log) · [Mass block](reciprocal.md)

In units of L choose the compact radial bump $f=(1-|x|^2/b^2)_+^5$, $b=.15$ with Euclidean coordinate norm, and $G=Cf$, $C=42/(\pi^2 b^4)$. Use the same scalar event operator in every internal channel. Couple a prescribed internal source j to this profile. Restrict the trial field to $f(x)u$, and require its equation paired with G to hold for every internal component. With $D_n=n^{-1}\sum Gf$, $P_n=-S$ this gives
$$
(P_n I+D_n K/h^2)u=D_n j,\qquad
u=h^2(s_n I+K)^{-1}j,\qquad s_n=h^2 P_n/D_n .
$$
This is a specified finite detector rule. It uses the observed count for all mass and source terms. It tests the equation on a trial subspace and inverts there. The [unrestricted retarded field](fields.md) inverts first. Their difference is physically important.

By radial integration $D=\int Gf=42/132$ and $P=-\int G\Box f=50\cdot42\cdot2/(9\cdot10\cdot11 b^2)$. Indeed one quarter of the Euclidean gradient integral belongs to time and three quarters to space. The resulting quotient is 592.59259. Using the same profile for both ends makes the projected kinetic contribution positive in this instance. A time-dominated test need not have this sign.

The empirical Gram SD is at most $C/\sqrt n$. Use [the weak bound](weak.md) for $P_n$ with the same C. On an event of probability at least $1-2/225>.99$ both readings lie within 15 SD bounds of their means. No independence enters. Write $x=(\text{bias}+15\text{ SD bound})/P$ and $y=15C/(\sqrt n D)$. Then $|s_n/s-1|\le z=(x+y)/(1-y)$ with $s=h^2P/D$. For z<1 and every spectral value $t\ge0$,
$$
\left|\frac{s+t}{s_n+t}-1\right|\le\frac{z}{1-z}.
$$
Integrating with positive spectral weight proves the same bound for **every diagonal susceptibility simultaneously** for the fixed profile. This includes the same-port correction and the mediator port. It does not control relative error for nearly cancelling mixed readings. For $k=10^{-25}$ m the worst bound over the five lengths at the baseline and most adverse tested species spacing is below .000754. Probability is per preparation and scale. The bound does not estimate the probability of simultaneous success of five independent trials.

This transfer is a consequence of using the same Gram count and identical kinetic operator. A common positive rescaling cancels out of the quotient. If the mass part uses a different Gram count $D'_n$ then $K$ is effectively scaled by $D'_n/D_n$ and a sharply tuned null or resonance test can discriminate the two. Although the analytic formula works for any positive K, at these tiny h the probe samples only the extreme infrared of the proposed block. It does not resolve a dimensionless mass squared of six or distinguish all completions at high frequency. No microscopic control law for implementing this spacetime projection in real time has been established.
