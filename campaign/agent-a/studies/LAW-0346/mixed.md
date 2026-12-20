# Mixing clock readings and taking the thermometer limit

[Agent B #733](https://github.com/prabhatg/no-time-physics/pull/733) · [Forecast](ward-plan.md) · [Checks](ward-check.js) · [Scores](ward-check.log)

## Which clocks give uniqueness?

Suppose two ideal clocks run at fixed periods a and b with irrational ratio and a common origin. Allow either order of launch and stop. Among $N+1$ fractional parts of $j a/b$ for $0\le j\le N$ some pair lies in a common interval of width $1/N$. Subtraction gives integers p and q with $0<\delta=|pa-qb|<b/N$, both positive once $b/N<a$. Every positive integer multiple of δ is itself executable. Thus the allowed delays are dense on the positive axis. Stationarity during all launches and a common origin are substantial assumptions. Two independent sets of lags lack this property.

For a normalized visible kinetic measure dZ with bounded support in $[0,B]$, the impulse response $G(t)=\int\sin(\omega t)\,dZ/\omega$ is continuous and 1-Lipschitz by the cosine derivative bound (use t at zero). Hence all mixed delays determine all its values. A measured finite grid through time T using $\lceil T/\delta\rceil$ positive multiples and $G(0)=0$ gives nearest-neighbor uniform error at most $\epsilon+\tau+\delta/2$ with additive error ε and timing error τ. Odd derivatives at the origin determine every moment of $\omega^2$ by bounded support. Polynomial approximation on $[0,B^2]$ then determines the measure, entrywise for matrix ports by polarization. A zero mode precludes a normalizable ground state. Exact identification of the measure by itself does not select occupancy or recover uncoupled sectors. For a positive gap, the [prior finite theorem](../LAW-0345/check.md) uses $2d$ mixed samples for at most d visible lines when $B\delta<\pi$.

## Attack at the measured defect

Reuse the exact four-anchor calibration from [LAW-0345](../LAW-0345/check.md). The matrix M columns are the kinetic and first three work weights. A fifth line at w with kinetic weight $r=10^{-12}$ requires a unique anchor change $\Delta z=-rM^{-1}\mathrm{column}(w)$. The [previous interval log](../LAW-0345/check.log) verifies positivity and bounds each absolute anchor change by 4e−12. Because the anchor frequencies are .5, 1, 2 and 3, the summed weighted anchor error is below 1e−10 for either weight below. The relative Gram defect remains $1.61139\times10^{-9}$. At $w=10^{-14}$ the ground X grows 101-fold. At $w=10^{14}$ this happens to Y. Crucially
$$
 |\Delta G(t)|\le\sum_i|\Delta z_i|/\omega_i+r\min(t,1/w).
$$
At bounded error $10^{-6}$ even perfect timing cannot guarantee separation through $10^5$ time units. In the hard case this holds at **all** times. Arbitrarily many readings with bounded systematic errors cannot remove the ambiguity.

For each named pair take one extra reading. Define $f(\omega)=1/\omega$ for soft position and $f(\omega)=\omega$ for hard momentum. Read $R(t)=\int f(\omega)\sin(\omega t)dZ$, using G or a new direct acceleration meter measuring $-G''$. For a known anchor reference with weight z, write its total moment $A=\sum z_i f_i$ and response $R_0(t)$. The ground estimate is
$$
 \widehat V=\tfrac12[A+(R_{\rm read}-R_0(t))/\sin(wt)].
$$
Its absolute error is at most $[D+(D+\epsilon+\tau\int\omega f\,dZ)/|\sin(wt)|]/2$ where $D=\sum|\Delta z_i|f_i$. Apply this separately to each rival to bound its relative error. The soft reading needs about $1.57\times10^{14}$ time units and timing tolerance $10^{-6}$. The hard reading uses a Pell difference of order $10^{-14}$ and timing tolerance $10^{-17}$. The hard experiment requires a new bandwidth and gain, and cannot be implemented by differencing noisy displacement records at that resolution. Both tests presume the targeted frequency, anchor preparation and gain are known. They distinguish the declared pairs only. An absolute error floor on timing the executed difference includes accumulated drift of both clocks. For the soft delay take $t=\pi(q\sqrt2-1)$ with q nearest $(1+1/(2w))/\sqrt2$. Rounding moves t by at most 2.23, leaving $|\sin(wt)|>.99$. For hard take $t=\pi(\sqrt2-1)^{38}$, a positive mixed difference by binomial expansion. This gives $8.94693\times10^{-15}$ and $|\sin(wt)|>.77$. With additive tolerance $10^{-6}$, the worst of the four relative error bounds is .130%. The numerical checks use floating arithmetic and the small Pell power directly, avoiding cancellation in the difference of large ticks. No claim is made that physical clocks maintain them.

## Long-time temperature, including finite preparation

Use [the preceding conformal model](../LAW-0345/thermal.md), with time and gap in Hubble units. Its ideal spectrum is $R(E)=E/[2\pi(\exp(2\pi E)-1)]$. It obeys $0\le R''\le1/6$. Indeed for $z=\pi |E|$,
$$
 R''=(z\cosh z-\sinh z)/(2\sinh^3 z).
$$
Comparison of powers gives $0\le z\cosh z-\sinh z\le z^2\sinh z/3$, since $2j\le 2j(2j+1)/3$ for $j\ge1$. Use $\sinh z\ge z$ and continuity at zero. The squared Fourier transform of the real switch $\chi=\sin^2(\pi t/T)$ on $[0,T]$, normalized to unit integral, is even. By Parseval its second moment is $\int|\chi'|^2/\int\chi^2=4\pi^2/(3T^2)$. The first-order Taylor term cancels. Adding the prior smooth preparation error gives
$$
 |R_{L,T}(\pm E)-R(\pm E)|\le
 \frac{\pi^2}{9T^2}+\frac{16I^2}{\pi^2L^2(3T/8)},\qquad
 I=\frac{1-e^{-T}}2\frac{(2\pi/T)^2}{1+(2\pi/T)^2}.
$$
Up and down rates differ exactly by $E/(2\pi)$ in this leading-order theory. The commutator fixes their difference, and convolution preserves the linear function. A real symmetric state correction cancels. Thus a positive excitation rate u gives relative temperature $2\pi E/\log(1+E/(2\pi u))$, monotone in u. At fixed $E,L>0$ the preparation term is $O(L^{-2}T^{-5})$ and the switching term is $O(T^{-2})$. The inferred temperature tends exactly to $H/(2\pi)$. The two iterated limits $L,T\to\infty$ agree. This does not assert uniform relative accuracy at unbounded gaps, vanishing preparation length or fixed nonzero detector coupling as duration diverges. The weak-response coefficient is taken first. The clock, continuum geometry and normalization remain inputs. A fundamental metric producing the same records is allowed.


For L=1 or 256 and tested gaps .25, .5 and 1, the numerical temperature bounds relative to the target span [.72823,1.11390] at T=64, [.99089,1.00877] at T=256 and [.999965,1.000035] at T=4096. These are bounds on the expectation and do not include shot uncertainty. The original planned 320-bit re-solve was interrupted by the workspace outage. The finite tests use prior interval enclosures and a post-score JavaScript evaluator.
