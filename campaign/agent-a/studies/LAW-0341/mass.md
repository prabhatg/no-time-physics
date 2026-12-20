# A massive link channel inherits a growing mode

[Exploratory registration](mass-plan.md) · [Interval constants](mass.py) · [Output](mass.log) · [Massless control](link.md)

The measured link field is quiet on the registered positive sources. Does it support the same massive block that explained the corrected spectral response? We test the [Johnston chain prescription](https://arxiv.org/abs/0806.3083) using the logarithmic finite-density correction (see also [Johnston on discreteness corrections](https://arxiv.org/abs/1411.2614)). The following pole argument is an analytical extension with independently checked inequalities. No claim of priority.

Write $G_0=\ell^2\mathcal L/(2\pi\sqrt6)$ on the sampled events, with strict link matrix $\mathcal L$. It already includes integration volume. To couple K in the same basis at every site, use $G_0(I+G_0 K/k^2)^{-1}$ with event and internal factors acting on distinct indices. Each mass eigenchannel reads $G_m=G_0(I+m^2G_0)^{-1}$. This is a finite polynomial on every finite order because the strict triangular matrix is nilpotent. In the chain expansion the open intervals of consecutive links are disjoint. Their emptiness probabilities multiply after insertion of the chain vertices. Thus on averaging, the exact retarded convolution series on bounded spacetime regions is the geometric resolvent of the mean massless kernel. Absolute convergence follows by the finite-volume ordered-simplex bound. In a sufficiently rightward Laplace half-plane, the multiplier is
$$
\bar G_m(s)=\frac{F(\ell^2s)}{s+m^2 F(\ell^2s)},\qquad
F(y)=s\bar G_0(s),\quad y=\ell^2 s.
$$
Use the infinite homogeneous mean, zero spatial momentum and $s=q^2$ with q the temporal Laplace variable. Singularities refer to continuation of this transform. Finite matrices have no such singularity as functions of $m^2$.

## A simple zero on the physical sheet

Let $\eta=m^2\ell^2$, $z=s/m^2$, $c=\sqrt6/(2\pi)$, $\alpha=\pi/24$, $C=3\gamma/2-1-\log4-\tfrac12\log\alpha$. For **every** $0<\eta\le10^{-8}$ there is one simple zero of $z+F(\eta z)$ within radius $.1\eta$ of
$$
z_0=-1+c\eta(\log\eta+C+i\pi).
$$
The disk is wholly in the upper half-plane. There is a conjugate zero below. In particular this is not a resonance found by continuing through the cut.

**Remainder.** With $j=1/(2\pi\sqrt6)$, the radial integral of [the detector calculation](detector.md) and the series of $K_1$ give on the principal slit
$$
F(y)=1+j y\sum_{n\ge0}w_n y^n
\left[\tfrac12\log y+\tfrac14(\psi((n+2)/2)-\log\alpha)
-\log2-\tfrac12(\psi(n+1)+\psi(n+2))\right],
$$
$$
w_n=\frac{\pi\Gamma((n+2)/2)}
{2\alpha^{(n+2)/2}4^n n!(n+1)!}.
$$
Termwise integration follows from the exponential fourth-power decay and absolute convergence on compact slit subsets. The leading analytic coefficient uses $w_0=12$, $6j=c$. For $n\ge0$, Cauchy–Schwarz in the gamma integral gives $w_{n+1}/w_n\le\sqrt{(n+2)/2}/[4\sqrt\alpha(n+1)(n+2)]<1/2$. This also bounds the integrated series with the log taken in absolute value, using $|\log u|\le u+u^{-1}$ inside the radial integral, at the small arguments used here.

Set $D=10-\log\eta$. On the circle $z=-1+\delta$ we have $|\delta|\le.4\eta D<.01$. Hence $|\log z-i\pi|\le2|\delta|$. The bracket in the series is bounded by $D+2n$ from the harmonic sum for the digamma at integers and monotonicity between them. For $n\ge1$ the absolute contribution is bounded by $4\eta^2(D+4)$ using $12j<1$, $|\eta z|\le2\eta<1$ and $\sum_{n\ge1}2^{-n}(D+2n)=D+4$. We use a looser $400\eta^2(D+2)$ in the interval calculation. Consequently
$$
|z+F(\eta z)-(z-z_0)|
\le .4\eta^2D(D+4)+400\eta^2(D+2)<.1\eta .
$$
After dividing by η the bound is increasing up to the checked endpoint. Rouché's theorem gives the stated count. The numerator equals $-z$ there, so no cancellation is possible.

Writing $\sqrt z=x+iy$ on the principal branch gives $.9<y<1.1$ and $\eta<2xy<1.4\eta$, so $.45\eta<x<.8\eta$. In particular $\mathrm{Re}\,q>0$. The [interval table](mass.log) uses $1/m$ as a supplied reduced wavelength and 299792458 m/s. At the nominal spacing a **scalar test** with reduced wavelength 3.8616e−13 m has a mode e-fold time between 8.27e24 and 1.48e25 s. A scalar at 2.1031e−16 m has 1.34e15 to 2.38e15 s. Neither calculation models a spinor or proton. Rounded figures are illustrative.

The exact hidden mode of [the reciprocal proposal](reciprocal.md) has $m=\sqrt6/k$. At $k=10^{-25}$ m its mean zero-momentum growth time would be roughly $10^{-14}$ s **if** promoted to this link dynamics. X alone is blind to it, Y is not. At $k=10^{-19}$ m it is of order $10^4$ s. For finite truncations, the positive eigenmasses seen by X have the same issue when their η is in range. This result tests a specified causal feedback prescription. The numbers are neither observed lifetimes nor a bound on the fastest growth, typical growth on one finite order, or onset in a localized pulse experiment. A different kernel, mass vertex or state prescription requires a fresh stability calculation.

## Independent review extension · counting other zeros

The independent reviewer of the link argument supplied a way to exclude other physical-sheet zeros in this mass range. For $\operatorname{Re}w>0$,
$$
wK_1(w)=e^{-w}\int_0^\infty e^{-v}\sqrt{v(v+2w)}\,dv.
$$
First take real positive w and substitute $v=w(t-1)$ in the integral over $t\ge1$ for $K_1$ with weight $\sqrt{t^2-1}$. Continue analytically. The modulus is at most $1+\sqrt{\pi/2}|w|^{1/2}$. The normalized radial measure $4\pi j u e^{-\alpha u^4}du$ has fourth moment $1/(2\alpha)$. Thus $|F(y)|\le1+2|y|^{1/4}$. Any zero satisfies $|z|\le1+2(\eta|z|)^{1/4}$, forcing $|z|<2$ by dividing by $|z|$ when it is at least two.

On this disk the n≥1 tail estimate still holds with the loose constant 400. Indeed bound $|z|^{n+1}\le 2^{n-1}|z|^2$ and $|z|^2|\log z|\le4(\log2+\pi)$ before summing, retaining the factor $(2\eta)^{n-1}$. Since $|z\log z|\le2(\log2+\pi)$, the n=0 term and this remainder imply $|z+1|\le\eta D$. On the upper half-plane use $\log z=i\pi+\log(1-\delta)$ to reapply the circle error estimate with this weaker δ bound. The factor .4 in that estimate comes from $c<.4$ and suffices also with $|\delta|\le\eta D$. Every such zero must be in the certified disk. The lower half is conjugate. Thus the pair exhausts the slit for this one scalar mass. This extension is analytical. It does not count modes on other sheets or in a different mass sector.

For generic smooth compact source and detector pulses with nonzero spatial integrals and temporal transforms nonvanishing at the pole, the same square-root argument as in [the minimal inverse test](pole.md) gives a singularity of their localized delay transform at the corresponding q, even at nonzero finite separation. The simple pole in s has nonzero numerator. The spatial integral near zero momentum has a nonzero term proportional to $\sqrt{q^2-q_*^2}$. There is no singularity at larger real q-part because the poles above exhaust the physical sheet and adding spatial momentum moves their temporal roots left. This gives a lower bound $\operatorname{Re}q_*$ on the late-delay exponential limsup of this mean reading. The single-mode times printed in the table still give no time of detection.
