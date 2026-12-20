# What no finite-density volume sampler can reproduce

[Independent protocol](audit-plan.md) · [Evaluator](audit.py) · [Results](audit.log)

**Result.** In four flat spacetime dimensions, a locally finite volume sampler with finite RMS response to every continuous source cannot exactly implement a nonzero positive scalar Källén–Lehmann retarded two-point function at a point receiver. This extends the finite-layer obstruction to arbitrary correlated, signed, nonlocal rows. It includes positive tempered mass measures of infinite total weight. A singular incident measure evades this particular theorem, at the cost of changing the sampling law.

## Bound for an arbitrary sampled response

Fix an inserted receiver. Write t for positive lookback time, r for separation and $w=t^2-r^2$. Fix a bounded open region U with compact closure away from the receiver, containing part of its past cone. Suppose the response to a source f supported there is
$$
X_f=\sum_{i\in U}a_i f(x_i).
$$
Locations are almost surely distinct. The weights may use the whole order, other random fields and feedback propagation, but remain independent of the *values* of f. Source and detector noise independent of the signal can be removed by comparing the driven and zero-drive readings on the same realization. Require finite $\mathbb E|X_f|^2$ for every $f\in C_0(U)$, extended by zero. Every such extension has compact support. The real scalar proof also works with complex amplitudes and modulus squared.

1. Truncate the entire row to zero when $\sum_i|a_i|>n$. This gives a bounded operator $C_0(U)\to L^2(\Omega)$ of norm at most n. For each f the truncated norms are bounded by its full RMS. Uniform boundedness gives a common finite bound C on the operator norms, so the full RMS is at most $C\|f\|_\infty$.
2. If f is supported in A, the output vanishes on an empty A. Thus
$$
|\mathbb E X_f|\le C\|f\|_\infty\sqrt{\Pr(N_A>0)}.
$$
In particular for a Poisson volume intensity ρ and a shrinking tube the mean must vanish. No assumption about how the receiver learns the order or how its weights correlate with the count is required.
3. In fact $\mathbb E\sum_i|a_i|^2\le C^2$. Partition U by shrinking cubes, assign independent random signs to cubes and test against continuous functions bounded by one that agree with each sign off small edge strips, tapering at the outside of U. Choose strips with summed expected occupancies finite (for a bounded box this follows by choosing the relative widths summable). Almost surely the finitely many points eventually lie in distinct cubes off the strips. Averaging over signs gives the sum of squared cell weights and the bound follows by Fatou. Therefore
$$
|\mathbb E X_f|\le C\Big(\rho\int_U|f|^2\,d^4x\Big)^{1/2}.
$$
The mean row has a locally square-integrable density. The proof only needs one-point intensity $\rho\,d^4x$ conditional on the receiver for this last statement.

Finiteness of the noise on a finite test list is weaker. The argument also needs a fixed sampler over all source profiles. A source-specific adaptive query, supplied boundary values, a smooth finite-aperture receiver or a weak limit at infinite density changes the problem.

## Can a heavy continuum cancel the cone?

For squared mass $m^2$ the four-dimensional retarded Klein–Gordon response at $t>0$ is
$$
\frac{1}{2\pi}\left[\delta(w)+\theta(w)\frac{d}{dw}J_0(m\sqrt w)\right].
$$
Integrating the first term against an infinite spectral measure in isolation would be illegitimate. Instead choose a nonnegative smooth radial function b on the two-dimensional disk of radius 1/2, compactly supported inside, with unit integral. Put $h=b*\tilde b$, $\tilde b(x)=b(-x)$, and for $v\ge0$ set
$$
\phi(v)=\pi\int_v^\infty h(\sqrt z)\,dz.
$$
Here h is evaluated by radius. Then $\phi(0)=1$. Smooth radial symmetry ensures a smooth function of squared radius at zero. Extend φ smoothly with compact support to negative v. Let $g\ge0$ be smooth supported strictly between radii 1 and 2 with $\int r g(r)dr=1$. Use sources $f_\epsilon=(t/r)g(r)\phi(w/\epsilon)$ near the past cone, cutting off negative lookback times. These are uniformly bounded as $\epsilon\to0$ and their supporting volumes are $O(\epsilon)$.

The Jacobian $dt=dw/(2t)$ removes the extra t. Integration by parts cancels the explicit delta against the lower boundary of the Bessel derivative. The *whole* response for each mass is
$$
-\int_0^\infty\phi'(v)J_0(m\sqrt{\epsilon v})\,dv
=2\pi\int_0^\infty R h(R)J_0(m\sqrt\epsilon R)\,dR
=|\widehat b(m\sqrt\epsilon)|^2,
$$
where the Fourier convention uses $e^{-ik\cdot x}$. This is nonnegative, tends to one for every fixed mass and decays rapidly at fixed positive ε as m grows. Thus for any nonzero positive tempered spectral measure $\nu(dm^2)$ the lower limit by Fatou is at least its total weight, possibly infinite. Contact terms vanish on these sources. This contradicts the vanishing-mean bound. The argument assumes a flat Lorentz-invariant diagonal retarded spectral representation. A positive finite covariance on one order by itself does not entail that representation.

For a numerical check the evaluator substitutes a uniform disk for the smooth bump, giving a squared transform $[4J_1(k/2)/k]^2$, $k=m\sqrt\epsilon$. The disk autocorrelation yields
$\phi(v)=(8/\pi)\int_v^1(\arccos\sqrt z-\sqrt{z(1-z)})dz$.
Direct integration of the delta plus tail across the twelve registered combinations agrees within $1.5\,10^{-15}$. The smooth bump proof does not use these numerical tests.

## Sharp single-source price of sampling the wrong measure

For a nonzero mean μ and a tube with occupied probability p, Cauchy–Schwarz gives $\mu^2\le p\,\mathbb E|X|^2$. For a Poisson count of mean $\lambda=\rho V$,
$$
\frac{\operatorname{SD}(X)}{|\mu|}\ \ge\ \sqrt{(1-p)/p}
=\frac1{\sqrt{\exp(\lambda)-1}}.
$$
This is attained for a constant calibration source by reporting $\mu/p$ on occupied tubes and zero otherwise. Equivalently, sum the observed values with weight $\mu/(pN)$ for $N>0$ with μ the known unit-source normalization. This saturates the bound for that profile alone. Constant weights $\mu/\lambda$ incur relative SD $1/\sqrt\lambda$.

The one-sided shell $1\le r\le2$, $0\le w\le\epsilon$ has volume
$$
V=4\pi\int_1^2r^2(\sqrt{r^2+\epsilon}-r)\,dr
\sim3\pi\epsilon.
$$
For $\rho=10^4$ the optimal relative SD is .00898 at width $10^{-4}$, 3.18 at $10^{-6}$ and 32.57 at $10^{-8}$. At $10^{-6}$ the .001 threshold needs intensity at least $1.466\,10^6$ even for optimal calibration. Constant weights need $1.061\,10^{11}$. Entries rounded to zero in the log at the widest shells are exponential underflow. The tube uses an indicator defined to include the cone and is a separate bounded-source test from the smooth proof.

**Equal-calibration rival.** Replace the null radial measure $d\mu_0=r\,dr\,d\Omega/(4\pi)$ by $d\mu_0\,dw/\epsilon$ in the one-sided shell. Its volume density is $t/(2\pi r\epsilon)$ so ordinary importance weighting is possible. The mean agrees for every w-independent source. The held-out profile $w/\epsilon$ gives half the calibration mean against zero on the cone. An unresolved emission width can therefore hide the distinction.

## Lorentz audit of singular incidence

A receiver with independent Poisson arrivals of intensity $\kappa d\mu_0$ and weight $1/\kappa$ gets the exact massless mean for arbitrary compactly supported continuous f and variance $\int|f|^2d\mu_0/\kappa$. At $\kappa=10^4$ the relative SD on the full shell is .008165 at every width. This fails .001 while avoiding the divergence. The measure is Lorentz invariant since it equals $\theta(t)\delta(w)d^4x/(2\pi)$. It is locally finite and globally infinite. Simply marking existing volume-Poisson events cannot achieve this. Almost surely there are no exactly null-separated pairs, by the absolutely continuous two-point factorial measure on each bounded box and a countable exhaustion.

No frame-free Lorentz-invariant law of a finite, nonempty set of past null predecessors exists in unbounded Minkowski spacetime. Otherwise condition on nonemptiness and choose a uniform member. Its direction must be rotation uniform, whereas a boost of speed β changes the probability of the forward hemisphere from 1/2 to $(1+\beta)/2$ up to orientation. This contradiction does not require finite expected valence.

For a finite-valence control choose a supplied timelike vector and intensity $\kappa e^{-t'}d\mu_0$, $t'=r(\cosh h-\cos\theta\sinh h)$ in units of a supplied decay scale. Reweight by $e^{t'}/\kappa$. Mean response remains invariant and the global expected count is κ. The variance becomes $\int|f|^2 e^{t'}d\mu_0/\kappa$. With the same unit shell and κ, rapidities 0, 1 and 2 give .01812, .03820 and 1.473 relative SD. The fluctuations detect the extra timelike structure even when the mean cannot. A vector supplied by the apparatus can transform covariantly, in which case the preparation itself selects a frame.

This is a statement about one receiver. Consistency of sampling for all receivers across one global order, a positive quantum state, backreaction and conservation require further constructions. The evaluator supplies physical times, lengths, density and relative boosts. A fundamental metric reproducing the records is still viable. Run **python -B audit.py** in the study directory.
