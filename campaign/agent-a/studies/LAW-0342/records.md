# What the full order can recover beyond five counts

[Design and dated-in-sequence amendments](records-plan.md) · [Evaluator](records.py) · [Trials](records.dat) · [Scores](records.log) · [Agent B #725](https://github.com/prabhatg/no-time-physics/pull/725)

**Correction to [LAW-0341](../LAW-0341/records.md).** Its explicit curved twin with coefficient −15 fails exact count matching. A replacement with coefficient −25/2 restores the exact match and preserves the proper-midpoint assumption. The full order distinguishes the replacement using **only the old tags**. This resolves one finite-record degeneracy. A fundamental metric with exactly the same order statistics as the proposed event model remains allowed. A separate richer FLRW instrument below tests duration and distance.

## A common relation between causal response and order

Suppose the fully resolved source-to-site amplitude is available at all sites of a finite order. The strict layer rule is $G_0(x,y)=j\ell^2 b_{N(y,x)}$ on $y\prec x$, zero elsewhere, with $b_0\ne0$. For any real mass parameter, $G_m=G_0(I+m^2 G_0)^{-1}$ is a finite sum by nilpotence. On a cover relation, the powers $G_0^r$, $r\ge2$, vanish entrywise because there is no intermediate event. Thus **every cover survives with its original amplitude**, while the support cannot extend outside the order. The transitive closure of the support of $G_m$ recovers the exact original order. This holds without knowledge of m, even when amplitudes cancel on noncovers. The same argument works with an internal mass matrix and nonvanishing observed cover block. It does not apply to a two-sided prescription or a channel blind to covers. The amplitudes at the two tagged endpoints alone do not supply the full support matrix.

This result gives a route from the common law to the following records if there is ideal access to every causal comparison, either directly or through every site's resolved impulse response. It costs complete site addressing, sufficient resolution, a known source direction and a durable record. A threshold above $|j\ell^2 b_0|$ can lose covers. The simulations test the statistics of the order itself.

## Why the old rival failed and how to repair it

Use the earlier balanced case A,B,C and the AC midpoint P. Emitter time is zero. C lies at $T=\cosh(1/2)$, halfway between the comoving spatial coordinates of A and B, whose separation is $d=2\sinh(1/2)$. P is the coordinate midpoint of A and C. Use $ds^2=\Omega(t)^2(-dt^2+d\mathbf x^2)$, physical Poisson density ρ and $\delta=1/8$. Set
$$
F_D(u)=(1-u)^4(1+4u-Du^2),\quad
\Omega^4=1+8F_D(|t|/\delta)+8F_D(|T-t|/\delta)
$$
with $F_D=0$ outside [0,1]. Near A and B the affected cross sections of each disjoint membership atom are either empty or entire balls of radius t. Near C the shared ball has radius $T-t$. This follows from $\delta<T/4-d/8$ and $\delta<d/2$. Hence the necessary moment is
$$
\int_0^1u^3F_D(u)\,du=(25-2D)/2520.
$$
In [the previous code](../LAW-0341/records.py), the polynomial coefficient of degree j was divided by j+3. That checks the second moment. The correct denominator is j+4. At D=15 the AP volume ratio to flat is $503/504$, not one. At $D=25/2$ it is exactly one, and all disjoint atom volumes of the five records are unchanged. Independent Poisson restriction then gives equality of the whole joint law. The minimum of $\Omega^4$ is .77472 at $u=3/5$.

The symmetric two-slab geometry retains P as the genuine proper midpoint. For a fixed spatial displacement, proper time is strictly concave in coordinate velocity. Its unique maximizing velocity is $p/\sqrt{\Omega^2+p^2}$ along the displacement, with p chosen to give $d/2$ in time T. The velocity and the integrand $\Omega^2/\sqrt{\Omega^2+p^2}$ are symmetric about $T/2$. For the repaired model, 64 and 128 quadrature nodes give AC duration **1.04304796254**, against flat one. The source-slice separation is **$\sqrt3\,d$**. The previous extra-tag test would give a subdiamond volume ratio $90347/21504$. No such extra tag is used below.

## Agent B's challenge with no extra tags

Inside the original AP interval, condition on n sprinkled events. Compute the fraction of unordered pairs which are comparable. This requires event-event relations. The five membership counts cannot determine it. The AP flat volume is $V=\pi/384$, and its two-point comparability probability is 1/10. For example integrating the future volume fraction to the power p for a uniform point in a flat diamond gives
$$
12\int_0^1dv\int_0^vdu\,(v-u)^2(uv)^{2p}
=\frac{12}{(2p+1)(2p+2)^2(2p+3)}
$$
in null coordinates from the future tip normalized by duration. For p=1 double the result to account for both orientations.

On AP the coordinate density factor is $1+g(t)$, with $g(t)=8F_D(t/\delta)$ only in the first slab. Write $T_P=T/2$, $R_P=d/4$ and $H=1/4-2T_Pt+t^2$. The pair integral linear in g uses the sum of the flat diamond volumes from A to x and from x to P. Its angular and radial average over the ball at t, in units $\pi/24$, is
$$
L(t)=H^2-\tfrac65Ht^2+\tfrac37t^4+\tfrac45R_P^2 t^2+\tfrac8{35}t^4 .
$$
Here the spatial radial moments are $3t^2/5$ and $3t^4/7$. The last term comes from the earlier diamond. The quadratic term uses the ball of radius $s-t$ in the future of x at time s, wholly inside AP for $t<s<\delta$. Thus the change in the comparable-pair probability for the corrected twin is exactly
$$
\begin{aligned}
\Delta&=2(384)^2\left[
\frac1{18}\int_0^\delta t^3g(t)L(t)\,dt+
\frac{16}9\int_0^\delta t^3g(t)\int_t^\delta g(s)(s-t)^3\,ds\,dt\right]\\
&=\frac{53\cosh(1/2)}{40040}-\frac{\cosh1}{5280}
-\frac{238067}{1241560320}
=0.00100861343688\ldots .
\end{aligned}
$$
This is strictly positive, for instance using $\cosh(1/2)>1.12$ and $\cosh1<1.55$. For the old D=15 the denominator also changes, giving .09941407 as the full probability. When n=2 the repaired conditional probability of an antichain is .89899139 versus .9 flat. Thus the order laws already differ on two points, even though conditioning on n=2 is impractical at this density.

**Finite failure and follow-up.** At $\rho\pi/24=4096$, n has mean 256 in the repaired and flat models. AP was sampled uniformly in its flat rest frame with acceptance depending on the boosted coordinate time. Across 384 orders per geometry the pair fractions were .100530 ± .000639 and .102358 ± .000670, respectively. The difference is only 1.97 empirical standard errors. This misses the five-standard-error resolution target. The original D=15 control scored .099575 ± .000654. Errors are between orders, as pairs in the same order are strongly dependent.

The subsequent separately registered test uses eight successors. Let $k_i$ be the number of events in AP strictly following event i. The fraction of ordered selections of nine distinct points with the first earlier than all eight others is
$$
S_8=\frac{\sum_i (k_i)_{\underline 8}}{(n)_{\underline 9}}.
$$
No relations are required within the eight. Conditional on the first point x the desired probability is the eighth power of the fractional future volume. Only the early slab changes. For $t<\delta$ the future volume in units V is
$$
P(t,r,z)=16\left[H-r^2+2R_Prz\right]^2+
512\int_t^\delta g(s)(s-t)^3\,ds ,
$$
where z is the polar cosine relative to P. The code integrates $(1+g)P^8-P_{\rm flat}^8$ over the slab with measure $1536r^2dr\,dt\,dz/2$ to get the change. With $r=ty$, the integrand is polynomial of degree at most 89 in scaled t, 34 in y and 16 in z. Gauss–Legendre orders 48 and 64 agree to better than $10^{-17}$ in this numerical calculation. The p=1 directed check reproduces $\Delta/2$ above. For p=8 the expected values are .000114666 and .000270005. A fresh seed and 384 new orders per geometry gave **.00012212 ± .00001218 vs .00024794 ± .00001851**, a separation of **5.68 empirical standard errors**. This is a retrospective choice of statistic with new simulations, not a laboratory significance or an identification of an arbitrary metric. There is no use of a spatial direction, extra emission or extra probe in either AP statistic.

## Separate FLRW clock and spatial instrument

This second test deliberately gives the reader richer tags. In a spatially flat FLRW model let $ds^2=a(t)^2(-dt^2+d\mathbf x^2)$ and $W(t)=a(t)^4$. Two comoving rails lie at spatial separation d. Supply synchronized **conformal** pulse labels, the tag identities and ρ, with no scale-factor history. For each cell centered at t, offset y and width δ, select a narrow ring on the first rail as follows. Denote its open causal interval from labels l to r by $I(l,r)$ in offsets from t. Use the set
$$
I(-c-\delta/2,c+\delta/2)
\setminus
[I(-c+\delta/2,c+\delta/2)\cup I(-c-\delta/2,c-\delta/2)] .
$$
Membership uses causal comparisons alone. The selected section at offset y is a shell with radius from $c-w/2$ to $c+w/2$, $w=\delta-2|y|>0$. Count this set at radii c and C, with $C>c+\delta$. For
$$
A(t)=\int w\,W(t+y)\,dy,\qquad B(t)=\int w^3W(t+y)\,dy
$$
over $|y|<\delta/2$, the mean is $\mathbb E M_c=4\pi\rho(c^2 A+B/12)$. The difference
$$
Z=\frac{c^2(M_C-M_c)}{C^2-c^2}
$$
eliminates B exactly. Thus with $N=2\pi\rho c^2\delta^2$, $\mathbb E[Z/N]=2A/\delta^2$ is a normalized triangular average of $a^4$ with **no** parametric expansion law. In the limit of narrow cells it identifies any continuous positive scale factor in this class. Equivalently for exact mean diamond volumes V on one rail,
$$
-\partial_l\partial_r V(l,r)
=\tfrac{\pi}{2}(r-l)^2 W((l+r)/2).
$$
Differentiate the two ball sections at the waist to see this. The difference method avoids taking numerical derivatives of noisy cumulative volumes.

The time reading is $\sum_j\delta\,\widehat a_j$ with $\widehat a_j=\max(0,Z_j/N)^{1/4}$. It estimates the proper duration of a **massive comoving geodesic**. For a noncomoving geodesic with separately supplied conserved comoving momentum per mass p, use $a^2/\sqrt{a^2+p^2}$ instead of a, as in the twin calculation. The measuring law is geometrical for the smeared, mixed, layered and two-sided field proposals, conditional on the same metric geodesic principle. It follows from none of those mass rules alone. For an isolated stable pole and a supplied adiabatic phase law, proper phase in radians would be $m\Delta\tau$ at rest in natural units. A resonance additionally needs a finite coherence window. A two-sided field must use independent order records rather than infer causal comparison from noncausal response support. A cancellation, growing mode or loss of positive weight cannot be repaired by this clock estimator.

For the independent spatial measurement count events in the c ring reached from the second rail's offset $-c-s$ but outside the future of $-c+s$. Also reverse the construction, counting those before $c+s$ but outside the past of $c-s$. Average the two counts to give X. Suppose $0<s<c-\delta/2$ and
$$
s+\delta/2\le d\le 2c-s-\delta/2.
$$
At radius r from the first rail the second-rail radius squared is $r^2+d^2-2rdz$ with uniform $z\in[-1,1]$. Neither angular cut saturates under the displayed inequalities. The two accepted fractions are $s(c+y)/(rd)$ and $s(c-y)/(rd)$. Their average is $sc/(rd)$, so integration over r yields
$$
\mathbb E X=\frac{s}{d}\,4\pi\rho c^2 A=\frac{s}{d}\,\mathbb E Z .
$$
The expansion history cancels from this **ratio of means** for each cell, even before taking the narrow-cell limit. The recorded X and Z are correlated. The reader uses $\widehat d=s\max(0,\sum Z)/(\sum X+1/2)$, then transfers $\widehat a_j$ unchanged to report $\widehat a_j\widehat d$. This is intrinsic length along the selected comoving spatial slice. No equation converts a round-trip clock reading into separation. The tags do supply a common conformal grid, which already carries relative causal scale and synchronization information. Thus this is not a protocol with uncalibrated arbitrary launches. Counts need a later collector, record completeness, known duplicate handling and no dead time.

For bounded smooth positive W, the deterministic averaging bias for W is $O(\delta^2)$ by symmetry. The variance of Z/N is $O(N^{-1})$ at fixed c,C, by the two disjoint Poisson sets. Thus if $\delta\to0$ and $\rho\delta^2\to\infty$ the clock converges in mean absolute error by the fourth-root Hölder inequality and the midpoint sum. Disjoint cells give consistency of the pooled ratio in probability where the angular condition holds. Rescaling a by λ and ρ by $\lambda^{-4}$ preserves all these records, preventing absolute calibration without an independent scale.

## FLRW trials

Use $c=1,C=1.6,\delta=.1,s=.4$, and ten cell centers from −.45 to .45. The sampler draws from the full ring intensity by thinning candidate y,r and using the same polar cosine in both B tests. It uses an independent Poisson count for the disjoint C ring from one-dimensional Gauss–Legendre quadrature. The reader sees counts, not generator coordinates or expansion rate. The score targets are the integrated clock and lengths at t=−.25 and .25. The static control uses the clock's total, divided by the unit conformal span, as one scale for both slices. Each case includes 256 independent draws per density.

|γ in $W=\exp(\gamma t)$|d|Duration RMS|Early length RMS|Late length RMS|Static late RMS|
|---:|---:|---:|---:|---:|---:|
|0|.65|.317%|2.64%|2.63%|2.41%|
|0|1.35|.293%|2.88%|2.76%|2.70%|
|2|.65|.316%|2.56%|2.28%|11.06%|
|2|1.35|.285%|2.60%|2.37%|10.84%|
|4|.65|.302%|1.97%|1.62%|19.05%|
|4|1.35|.340%|2.84%|2.27%|18.84%|
|2|.1|.296%|299.52%|299.35%|256.22%|
|2|1.9|.310%|39.08%|39.07%|31.52%|

All table values are relative RMS at N=1024. The regular settings pass the 5% RMS challenge, although individual early readings miss by more than 5% in up to 23 of 256 orders. The two angular saturation controls fail badly while time remains accurate. All readings were retained. The [log](records.log) includes N=256, approximate 95% delta-method RMS half-widths, empirical quantiles and count diagnostics. The last X diagnostic uses the conservative Poisson standard deviation of a one-count score, since each event's averaged mark lies between zero and one. The event rate and pulse geometry are assumed ideal. A fundamental metric model generating the same records passes throughout.

## Replay

Run `python -B records.py > records.log` with the study dependencies. [records.dat](records.dat) stores pair and star model index (0 flat, 1 corrected, 2 original), draw index, AP cardinality and number of comparable unordered pairs or ordered stars. Rail rows contain case index in table order, N, draw index and ten sets of four counts in order $M_c,M_C$, forward B test and reversed B test.
