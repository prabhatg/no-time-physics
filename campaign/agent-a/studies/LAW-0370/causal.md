# Causality, a formal attraction, and failure to settle

[Agent B #782](https://github.com/prabhatg/no-time-physics/pull/782) · [Decision frozen before causal scoring](causalplan.md) · [Finite example and bounds](causal.py) · [Outputs](causal.log) · [Growth certificate](instability.md)

## A correction to the proposed toy test

If a retarded matrix R has support on a causal order, then $R_{xy}=R_{yx}=0$ for incomparable x,y. Both $2R$ and $R+R^T$ vanish there. The proposed nonzero spacelike example cannot be built from this sum. A common future can couple them through $R^T R$. Another such coupling is the Hessian of the **interior volume** in a shared interval. That is the source of the separated growth in [0369](../LAW-0369/attack.md).

Take one bottom, two incomparable intermediate records a,b and n incomparable tops above both. Write positive weights q, $v_{ji}=\sum_{i<k<j}q_k$. A finite quadrature version of the mean density action has pair term $-\sum_{i<j}q_i q_j W(v_{ji})$. At unit weights, each bottom-to-top pair contributes $-W''(2)=29e^{-2}/3$ to the mixed derivative. The full entry rises from zero at n=0 to 83.72743 at n=64. A finite causal matrix and its inverse keep the entry exactly zero. This discretizes the integral with smooth W. It is not a sample of the integer layer weights.

## What the two histories actually determine

Let the average field be h and the difference be d. Copying the mean action gives
$$
 S[h+d/2]-S[h-d/2]=d^T S'[h]+O(d^3).
$$
Linearize at a stationary background with symmetric Hessian H. Variation in d gives Hh. Merely copying the branches preserves the common-future term. A closed-time-path effective action after integrating out specified microscopic degrees of freedom can instead have
$$
 \Gamma=d^T(Hh-J)+d^T(R-H)h+\tfrac i2 d^T N d .
$$
This vanishes at d=0, has the appropriate branch-exchange conjugation for real R and symmetric real N, and gives $Rh=J$ there. These minimal checks do not determine R or the noise N. A positive quantum theory would have further state, commutator and spectral conditions. No microscopic doubled-history rule or initial state was specified by the one-history layer mean. We therefore cannot identify an arbitrary causal lift as its unique in-in equation.

A concrete endpoint lift follows by coupling a difference variable at each birth to its incoming count deficit $q_j-\sum_{i<j}q_i W(v_{ji})$, subtracting a fixed reference. Its Jacobian is
$$
 R_{jk}=\delta_{jk}-1_{k<j}\left[W(v_{jk})+\sum_{i<k}q_iW'(v_{ji})\right].
$$
This keeps the interior derivative and proves the support claim even for fluctuating density. It is a new choice of local equation, not variation of the full sum. Freezing the interval geometry and using external field amplitudes instead gives the alternative [0347 directed equation](../LAW-0347/response.md). The earlier study already used a doubled-history ansatz. Here the comparison isolates the extra choice, repeats the separated test and checks compact stability. On any finite order write R as $I-K$ after diagonal rescaling. Its inverse is $\sum_{n=0}^{N-1}K^n$ for N sites. Every product is supported on chains by transitivity. The [program](causal.log) verifies both inverses and the common-future Hessian. Causal response between the spacelike supports stays zero at every T, also for conserved combinations with the same compact supports. Their *static* interaction can use earlier timelike signals.

## Finite time, infinite time and two positive masses

In smoothing units the second lift on a trace-reversed field is
$$
 (I-K)h=\mu J,\qquad (Kh)(x)=\int_{y\prec x} W(\pi\tau_{xy}^4/24) h(y)\,d^4y,\qquad
 \mu=\sqrt6/4 .
$$
Use a fixed flat metric and conserved source, trace reversal and harmonic gauge. With zero incoming perturbation the convolution commutes with derivatives on a smooth causal preparation. A compact switching of a lone mass is inadmissible. The [conserved quadrupole](instability.md) instead varies a stress over an already present positive background. Truncate the past by initial data at time zero. On any fixed horizon T the spatial integration lies in a bounded cone and $|K^n h|\le \|h\|_\infty (C T^4)^n/n!$ with $C=4\pi\sup|W|/3$, by nested times and a ball bound. Thus the continuum Neumann series gives an actual unique causal solution on that horizon. Take spatial volume to infinity first. Increasing T does **not** give a stable static limit for general small compact perturbations.

[Independent Arb calculation](instability.log) locates a simple growing Laplace root within $10^{-10}$ of $0.37559833144084+5.05223865397196i$. The known unstable plane modes are only the start. The localized strain and disjoint tidal sensor leave a nonzero square-root branch after spatial integration. See the [derivation and hypotheses](instability.md). A polynomially bounded causal response would be holomorphic there. Thus no unique robust late force follows by waiting longer. This is a linear instability, with no nonlinear fate inferred. [0347's high-momentum divided differences](../LAW-0347/response.md) already exclude a positive all-scale spectral measure with local polynomial contacts. A positive spatial convolution below is not that condition.

There is nevertheless a sharply defined **formal static comparison**. Use the positive-real-axis expression obtained by analytic continuation from large Laplace frequency. Write $z=q^2$,
$$
 G(z)=\frac{\mu}{1-I(z)},\qquad I(z)=\mathbb E e^{-zS},\qquad S=Y/(4X)
$$
with independent densities $2\alpha y e^{-\alpha y^2}$ and $x e^{-x}$, $\alpha=\pi/24$, and $\mathbb E S=\mu$. This is [0347's transform](../LAW-0347/response.md), following three integrations by parts and the Bessel integral. At separated points remove the constant contact μ. If $S_n$ sums n independent copies of S, the normalized positive potential magnitude is
$$
 U(R)=4\pi\mu \sum_{n\ge1}\mathbb E\left[(4\pi S_n)^{-3/2}\exp(-R^2/(4S_n))\right].
$$
This representation proves a strict inward radial force for R>0. For two nonnegative bodies in disjoint balls with center separation larger than the sum of their radii, every force component toward the opposite center is positive. The energy has sign $-G_N M_1M_2 U$ after averaging the kernel over normalized densities. The 0347 massive fits to a few contrasts do not turn the heat parameters into particle masses.

**Large separations.** Let $N(t)=\sum_{n\ge1}\Pr(S_n\le t)$. The elementary renewal theorem gives $N(t)/t\to1/\mu$. Equivalently, stop at the first crossing of t. Wald gives $\mu(1+N(t))\ge t$, and truncating steps to a fixed upper size B gives $(\mathbb E\min(S,B))(1+N(t))\le t+B$ by comparison with the truncated crossing time. Finiteness follows from the positive probability of a step larger than a fixed small number. Send t and then B to infinity. With $s=R^2u$, $\mu\,dN(R^2u)/R^2$ therefore tends to du on compact positive intervals. Integration by parts against the Gaussian kernel controls both tails by the linear bound on N, exponential suppression at zero and $u^{-3/2}$ decay at infinity. The same holds for the differentiated kernel, which carries an extra $1/(2u)$ for $-R^2 U'$. Integrating the limiting Gaussians gives $R U\to1$ and $-R^2 U'\to1$. Fixed-radius averages inherit these limits.

**Short range.** For q below 3, [0347's Jensen bound](../LAW-0347/response.md) gives $G-\mu\le\mu\,8\sqrt{\pi\alpha}/q^2$. Above 3 use $I\le8\pi/q^4$. Splitting the radial Fourier integral yields
$$
 U(0)\le\frac{2\mu}{\pi}\left[24\sqrt{\pi\alpha}+\frac{8\pi}{3(1-8\pi/81)}\right]<10.73525 .
$$
For each Gaussian, the absolute radial derivative relative to its central value is at most $2/(e R)$ by maximizing $x e^{-x}$. At separation $R=1/32$ and equal ball radii $a=1/512$, the [interval computation](causal.log) therefore bounds the potential magnitude relative to Newton by $10.73525 R<.33548$ and the force ratio by $2 U_{\rm bound}R^2/[e(R-2a)]<.28210$. The sufficient separation for a ratio below .4 is $2a<R<.03726046$ in these units. No physical smoothing length has been fixed. The calculation does not use this unstable continuation as a torsion-balance prediction.

## Decision

Score one per failed or missing requirement and two per additional adjustable length as specified in [the supplement](causalplan.md). Compare the stipulated Einstein baseline, the bare action and the directed four-layer control. The horizon itself is a regulator, not an independently fitted length in addition to the smoothing scale.

|Model|Causal spacelike test|Stationary limit|Attractive IR|Positive physical spectrum|Length cost|Total|
|---|---|---|---|---|---:|---:|
|Linear Einstein with physical helicities|Pass|Pass|Pass|Pass|0|0|
|Bare symmetric four-layer variation|Fail as response|Missing|Missing|Missing|2|6|
|Directed four-layer lift|Pass|Fail|Formal pass only|Fail|2|4|

The directed score gives credit for the **formal** IR residue alone, the most favorable reading. Requiring a dynamically attained force there as well gives 5. No penalty is assigned for the number of unspecified functions, making the comparison generous. These are logic checks, not likelihoods. The stationary subtracted model and forward timing rival are separate constructions. Retire the unaugmented mean as a sufficient theory of Newton's force. Keep the finite optical calculation as a conditional prediction and the explicit causal lift as a failed control. Neither result eliminates other causal order dynamics.
