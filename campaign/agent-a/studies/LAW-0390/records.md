# Which records can replace a supplied expansion family?

[Clock rerun](clock.log) · [Ruler simulation](reader.py) · [Full distributions](reader.log)

Use spatially flat, homogeneous FLRW in conformal time on [0,1], with complete stored past, uniform recording per physical four-volume and given coeval labels. Normalize by the past of a reference tip at 1. Two tagged tips A and B have common age T and distance d. Both cones are inside the reference cone, e.g. centered symmetrically with $d/2\le1-T$. Observers have only order incidences, not T, d, coordinates or expansion powers. These are conformal gaps and comoving distances. A proper-time material standard, an absolute length or drifting selection efficiency is additional information.

## A lower bound on calibration

The original [0389 triple reader](../LAW-0389/records.md) uses the first two predecessor moments. Even population values of **any finite list of fork moments** plus fixed tagged volumes and one lens cannot solve the unrestricted problem.

Write $F(t)=\int_0^t A(u)(t-u)^3du$ normalized to F(1)=1 with A proportional to the fourth power of the scale factor. Thus $F''''=6A$. The event-time density in the reference cone is $A(t)(1-t)^3$. Conditional on t, a uniform companion precedes the event with probability F(t). The k-fork frequency is $p_k=\int F^k A(1-t)^3dt$. The intersection of two equal balls with radii $T-t$ has volume proportional to $(h-t)^2(h-t+3d/4)$ for $t<h=T-d/2$. Consequently
$$J(T,d)=F(h)+(d/4)F'(h).$$
Its d derivative is $-F'(h)/4-dF''(h)/8<0$ in the interior.

Start with $F=t^{12}$ and an interior configuration such as T=.5, d=.8. Add a smooth compact bump near h avoiding all tags with value one and zero derivative at h. It changes J. Use as many compensating bumps as measured positive k values in a late open interval above all nonterminal tags. These cannot affect the lens. For a bump v, integration by parts gives the moment derivative $\int v L_k$ with
$$6L_k=kF^{k-1}F''''(1-t)^3+[F^k(1-t)^3]''''.$$
The first nonzero powers of these polynomials at zero are $12k-4$, with positive coefficients. Hence they are independent on every open interval. Their evaluation vectors span the finite moment space (else a nonzero combination would vanish there). Narrow normalized bumps at suitably chosen points give an invertible derivative. The implicit function theorem therefore keeps **all measured moments exactly fixed**, and independently varies d to keep J fixed. Small changes preserve positivity of A on the compact supports, the unchanged start and normalization. At the containment boundary use the direction decreasing d. This proves a scoped nonidentifiability result. It does not cover every possible statistic of a triple. In the fixed 12/16 family one fork beyond the pair can distinguish the earlier two branches. No finite fork cutoff works uniformly over arbitrary smooth profiles.

## A power-free replacement and its cost

An exact-age slice is unnecessary in the limit. Given a uniformly chosen event X in the reference past, draw a fresh Poisson sample of M expected independent companions there. Keep X only if no companion precedes it. Repeat on independent preparations. This weights t by $\exp(-MF(t))$. Read the three incidences relative to the reference, A and B. Let y be the cube root of the fraction in A among kept events, q the fraction also in B among those in A. Invert $q=1-3s/4+s^3/16$ on [0,2]. At an exact slice $t<T-d/2$,
$$y={T-t\over1-t},\qquad s={d\over T-t},\qquad
ys={d\over1-t},\quad {ys\over1-y}={d\over1-T}.$$
For any fixed positive early support, the selected time concentrates at zero. For each ε>0 compare the tail above ε with the positive mass below ε/2 times $\exp[-MF(\epsilon/2)]$. Their ratio decays exponentially if $F(\epsilon)>F(\epsilon/2)$. Bounded convergence and the conditional law of large numbers then give both targets. The second formula cancels the leading common delay for narrow windows, since replacing t by its selected mean changes smooth averaged ratios by order variance. Interior slices can also be isolated by many companions with a narrow empirical predecessor-fraction band. At $d\ge2T$ silence gives only an inequality.

The minimum-event idea and shared lens are already in [0384](../LAW-0384/clock.md) and [0385](../LAW-0385/clocks.md). Here the new comparison is the finite-fork obstruction, unrestricted concentration argument, two choices of denominator and the explicit cost in independent probes. This is an enlarged record, not a fixed-triple success.

The simulator integrates the exact cell probabilities for $F=t^{12}$ or $.04342121t^{12}+.95657879t^{16}$ (unrounded mixture in code). It generates 10,000 multinomial trials for each cell conditional on obtaining 100,000 accepted X's. An empty lens or invalid inversion fails. At T=.6, d=.8 under drift the outcomes are

log₂ M | Acceptance per candidate | Hits within 3%, total-age units | Hits within 3%, gap units | Gap signed error, central 80%
---:|---:|---:|---:|---:
32 |3.17×10⁻⁶|0|5,400|−3.78% to −2.09%
48 |1.07×10⁻⁹|0|10,000|−.883% to .793%
64 |3.00×10⁻¹³|4,543|10,000|−.842% to .836%
88 |1.22×10⁻¹⁸|10,000|10,000|−.856% to .865%

The expected total record cost is $10^5(1+M)/p_{\rm accept}$ per trial, about $2.64\,10^{28}$ at 48. This is impractical. A one-order reuse of minima has correlated noise. The above counts cannot be transferred to that cheaper design. At T=.5 and 32 only 343 drift trials have usable readings and zero meet the gap target. With unrestricted smooth histories prepend an arbitrarily faint epoch of conformal duration δ, splicing smoothly just after the old start. Couple all later Poisson points exactly. At any finite exposure the probability of a changed record is bounded by the expected count in the altered regions, arbitrarily small, but d in total-age units scales by $1/(1+\delta)$. A guarantee uniform in the full family would require early visibility information. Distance per later gap survives that rescaling.

## Independent duration test

[clock.py](clock.py) repeats the 0389 pair-fraction power inference and nested full-past clock with seed family 390. Expected N is split equally between disjoint pairs and count increments. Normalize the first gap by the span from 1/3 to 2/3 (target 1/3 of that span). At $N=2^{26},2^{28},2^{30},2^{32}$ the matter median absolute relative errors over 100,000 shots each are 1.41454%, .70704%, .35590%, .17752%. Slope −.49865 versus the earlier −.50023, as predicted by smooth inversion of relative Poisson errors. The largest-budget central 80% is [−.336%,.339%]. Under drift the one-power clock tends to −2.509% bias and reaches 68,904 hits within 3% at the largest N. A material clock with independent rate calibration remains necessary to test the conversion to proper time. All these record distributions admit identical metric hosts.
