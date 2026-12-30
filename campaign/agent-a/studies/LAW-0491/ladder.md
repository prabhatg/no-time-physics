# How many frequencies can one ordinary random clock copy?

Exploratory follow-up to the [two-angle counterexample](triangle-audit.md). This is a finite trigonometric moment construction. Positivity and Fourier representations of such moments are established mathematics, see [Landau's survey](https://www.math.ucdavis.edu/~saito/courses/ACHA.READ.S03/landau.pdf). The point here is the physical calibration and what a resource bound would buy. No priority claim.

## Construction and domain

Fix a base angular frequency $\omega>0$, $z=e^{i\theta}$ with $0<\theta\le\pi/2$ and $r=\omega/\sin\theta$. Demand the isolated complex coherence generators $g_k=kr(z-1)$ for every harmonic $k=1,\ldots,n$. They set both phase velocity and loss. The target is **not** an arbitrary joint channel on the whole laboratory. We also want every superposition of exactly equal total energy to be perfectly protected, as in a shared fluctuating time.

Use an ordinary Poisson process of intensity $nr$ in laboratory time, independent of the setting, with one shared nonnegative advance per arrival. Select the advance and its probability by

$$
\tau_j=\frac{\theta+2\pi j}{n\omega},\quad
X_j=e^{i\omega\tau_j},\quad
p_j=\frac{1}{n^2}\left|\sum_{\ell=0}^{n-1}X_j^\ell\right|^2,\qquad 0\le j<n .
$$

At each arrival apply the same elapsed advance to every system, including composites. A population is unchanged. Equal-energy components receive exactly the same phase. For $0\le k\le n$,

$$
\sum_j p_j X_j^k=1-\frac{k}{n}+\frac{k}{n}z.
$$

To prove this expand the square. Summing $X_j^{k+\ell-m}$ over all roots gives zero unless the exponent is a multiple of $n$. For these k only 0 and n contribute. There are $n-k$ pairs for 0 and k pairs for n, contributing $n$ and $nz$ per pair respectively before division by $n^2$. At $k=0$ this proves normalization. The Poisson generator is therefore $nr(\mathbb E X^k-1)=g_k$. Negative gaps follow by conjugation. The construction gives exactly the same isolated channels and compositions with controls confined to that ladder, including an N-count independent reference. The lab reference and timing of the kicks are supplied. Exposing the marks, changing generator during an advance, or going beyond the calibrated energy span is a different intervention.

This single process also matches a multilevel model with generator $-\alpha|\Delta E|/\hbar+i\Delta E/\hbar$ on every coherence whose gap is in the ladder. One event implementation of that model marks individual energy intervals, rotating all levels above the selected interval together. The number of intervening intervals sets the relative exponent. Degenerate components see no phase change. That rule refers to the spectrum of the whole apparatus. It does not give a local interaction theory for free. It differs from the one-fixed-angle-per-selected-site rule tested by [the triple](experiment.md).

## The resource that must be fixed independently

Within common compound-Poisson time advances with no continuous drift and finite event rate $J$, the last harmonic alone requires $|1+g_n/J|\le1$. Squaring gives $J\ge nr$. The construction attains this minimum. At equality, a mean of unit phasors lies on the unit circle, forcing $X^n=z$ almost surely. Thus **every** minimum-rate rival matching the first and last harmonics must predict

$$
g^{\rm min}_{n+1}-(n+1)r(z-1)=r(z-1)^2.
$$

Indeed $\mathbb E X^{n+1}=z\mathbb E X$. Substitution yields the formula. Its magnitude is $2\alpha\omega$ and its imaginary part is $-2\omega(1-\cos\theta)$. The real part is $-2\alpha\omega\cos\theta$. At quarter turns the discrepancy is purely in the phase velocity, so contrast alone misses it. At $n=2$ the construction recovers the earlier two-angle rescue.

**Decision.** Hold out harmonic $n+1$ only if a separate microscopic count or justified dynamical principle already bounds $J$. Raising the budget from $nr$ to $(n+1)r$ and redistributing the advances fits the expanded ladder again. The observed generator itself provides only a lower bound. No finite rate reproduces this law on an unbounded ladder. This conclusion does not extend to unrestricted timed noise, additional Hamiltonian drift, or infinite-activity processes. The model treats clock advances as hidden random phases and does not identify their mean with calibrated lab time.

[Independent numerical identities in the author program](machine.py) check 44 constructions up to 64 harmonics, including inverse Fourier weights and a next-gap residual. The general argument is analytical. Lean checks the underlying activity inequality and second-harmonic obstruction, not the full finite Fourier proof. This final extension is pending independent review. It provides an explicit reason that simply adding another frequency cannot settle the origin of event order.

## Imperfect rate cap

Even an interval can distinguish the two rules. Write $D=r(z-1)$ and $q=J/r$. If the first and nth gains are exact, $u_k=1+kD/J$ at these endpoints. By Cauchy–Schwarz applied to the centered phasors,

$$
|\mathbb E X^{n+1}-u_n u_1|\le\sqrt{(1-|u_n|^2)(1-|u_1|^2)}.
$$

Subtract the additive target, multiply by $J$ and use the reverse triangle inequality. Since $1-|u_k|^2=2(1-\cos\theta)k(q-k)/q^2$, the compulsory error in the complex generator is at least

$$
\frac{2\alpha\omega}{q}\max\left(0,n-\sqrt{n(q-n)(q-1)}\right).
$$

It decreases on $n\le q\le n+1$. For $n=2$ and an independent cap $q\le2.5$, at least $0.6202\alpha\omega$ remains to the displayed precision. At 3 the new three-root construction fits exactly. A real protocol must propagate uncertainty in both endpoint gains, in the step angle and in the cap. A sufficient robust calculation is to minimize the complex distance bound over their joint calibration set. There are no such cap data here.
