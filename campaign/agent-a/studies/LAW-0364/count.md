# Reading null transmission from timelike counts

[Pre-score plan](countplan.md) · [Independent reader](count.py) · [Outcomes and finite-dose envelopes](count.log) · [The quantity H](../LAW-0363/null.md)

**Result.** One comoving rail and counts of short timelike intervals suffice in a homogeneous, spatially flat patch with constant physical intensity. There is no need to count inside an empty link. Unknown intensity defeats the reconstruction, even if a separate clock checks the full proper duration. I received the earlier formula and host specifications. No primary evaluator or numerical scores were shared.

## A candidate optical standard

Use a comoving emitter and a comoving reflector with immediate return. For metric $a(t)^2(-dt^2+d\mathbf x^2)$, each bounce covers the same conformal duration since the coordinate light speed is one and the coordinate separation is constant. Index those bounces without revealing the values of t or a. Select n intervals in the studied span and normalize their total conformal duration to 1. A spatially homogeneous patch lets one use this timeline at the emitter instead of traveling with the measured ray. A comoving emitter at the other endpoint must be registered by simultaneous events or two-way optical synchronization. The timing and overlap tests use separate streams on the same background.

The apparatus supplies a comoving congruence, a stable optical rail, the null propagation law, negligible switching time, alignment, and a homogeneous 3+1 volume family. Varying n at fixed span needs a shorter reference path or synchronized relays. Event order alone supplies none of these guarantees. No field-amplitude measurement enters the count estimate.

## Counts and duration

Let $h=1/n$, $I_j=[jh,(j+1)h]$, and count marks $C_j$ in the diamond spanning each pair of successive local bounces, on an independent Poisson stream. The diamonds have disjoint interiors. Set $N=\pi\rho/24$ in unit-span coordinates with initial scale one. For a general span T, N includes $T^4$. This is the expected count in a unit flat reference diamond. It is a dose parameter, not the realized total or number of trials.

$$
 E C_j = Nh^4 B_j,\qquad
 B_j=32 h^{-4}\int_{I_j} \min(t-jh,(j+1)h-t)^3 a(t)^4\,dt.
$$

The cross-section is a three-ball and the normalized weight integrates to 1. By symmetry for positive smooth a, $B_j=a((j+1/2)h)^4+O(h^2)$. Define $X_j=C_j^{1/4}$, $F=(3X_0-X_1)/2$, $L=(3X_{n-1}-X_{n-2})/2$ and $w_j=\int_{I_j}6t(1-t)dt$. End extrapolation removes the first-order error. The null amplitude and the duration in units of initial local scale times conformal span are estimated using distinct contractions of the same samples.
$$
 \widehat H=FL/\sqrt{\sum_j w_j C_j},\qquad
 \widehat T_{\rm proper}=\frac{\sum_j X_j}{nF}.
$$
The second ratio tends to $\int_0^1 a(t)dt/a(0)$. The independent oscillator check uses a supplied initial rate in these units, with total error sampled uniformly within ±.1%. Absolute seconds are not inferred. Mark any zero bin or nonpositive endpoint estimate unresolved. All starts remain in the denominator.

The noiseless quadratures have $O(n^{-2})$ error. For relative error $0<e<1$, the Poisson Chernoff bound and a union bound give failure probability at most $2n\exp(-e^2N\min(a)^4/(3n^4))$ for the entire vector. Thus $N/(n^4\log n)\to\infty$ suffices for consistency with resolution increasing. The estimate need not converge at fixed exposure. The [log](count.log) also propagates per-bin $e_j=\sqrt{3\log(200n)/E C_j}$ through the positive and negative weights. The following are conservative simultaneous sampling envelopes under the stated radiation model, rounded outwards. They do not include rail errors, density changes or model misspecification.

|n at N = 10¹²|99% design range for H estimate|Duration estimate|Radar ratio|
|---|---|---|---|
|32|.830934–.838080|1.495237–1.504754|.208030–.208639|
|64|.819681–.849552|1.480300–1.520221|.207072–.209598|

## Distance, tested separately

A remote comoving transponder gives an independently marked return at bounce m. For that event the radar distance divided by total host proper duration is
$$
 \widehat D/\widehat\tau=\frac{\sum_{j<m}X_j}{2\sum_{j<n} X_j}.
$$
Here $m=n/2$. This measures half the proper round trip. In radiation $a=1+t$ it gives $5/24$. The coordinate separation and emission proper separation in the adopted units are both 1/4. Hence interpreting the radar number as the emission separation is incorrect. These are distinct observables even with perfect clocks. A conformal dwell of .02 and separation .24 yield the same return as separation .25 with instant reflection. Add separate receipt and release records to remove this particular ambiguity. A return between bins needs interpolation or bounds. The simulated returns are deliberately aligned.

At n=64, N=10¹², all 4,096 starts in each profile passed the joint 1% tests on H, duration, the separate temporal calibration and the radar ratio. Radiation RMS errors were respectively .16368%, .15763% and .007911% for the three count estimates. At N=10⁶ all these n=64 preparations had empty bins. In the log −1 denotes an unavailable conditional RMS. With eight bins even infinite precision leaves the distorted history's temporal prediction around 1.47018 instead of 1.5. These are synthetic draws of the Poisson sufficient statistics with seed 364117, not a signal-to-noise estimate for a physical light source. For these profiles 18-point Gaussian quadrature integrates the piecewise polynomials within its exact degree in real arithmetic.

## A motion control on the radiation host

Use the rest diamond A between times 0 and 1 and two centered equal **conformal** intervals whose axes have opposite boosts $\pm\eta/2$. This measures the relative rapidity at their center. It does not require the boosted tips to be joined by physical freely falling clocks. Mark the tips separately, including the region beyond A where necessary. The time labels of marks inside A can be assigned by simultaneous radar records, or by averaging the conformal departure and return tick readings for a tagged scatterer with zero delay. This requires auxiliary optical measurements at the sub-bin scale, treated as ideal here. The estimator gets only the bins and order membership. The baseline counts do not give these extra tags.

Let $y=|t-1/2|$, $K=e^{-\eta/2}/2$, $d=(K-y)_+$. The two boosted diamonds intersect inside A. In the half with axial coordinate $z\ge0$ their common transverse squared radius is $1/4-y\cosh(\eta/2)-z\sinh(\eta/2)+y^2-z^2$ for $0\le z\le d$. Integrating the disks gives normalized slices
$$
 B(t)=48[(1/4-y\cosh(\eta/2)+y^2)d-\sinh(\eta/2)d^2/2-d^3/3],
 \qquad A(t)=32(1/2-y)^3.
$$
Their flat integrals are $e^{-\eta}$ and 1. In bin j, shared count $S_j$ and remainder $U_j$ have independent means $N\int_{I_j}a^4B$ and $N\int_{I_j}a^4(A-B)$. Use $-\log[\sum_j(\int_{I_j}A) S_j/(S_j+U_j)]$. The physical density approximately cancels *within* each stratum, and the smooth-history limit recovers the earlier [flat overlap rule](../LAW-0362/rapid.md). A zero denominator bin or zero total matched count is unresolved. The unstratified ratio gives a biased result.

|True rapidity|Raw infinite-dose reading|64-bin infinite-dose reading|N=10¹² RMS|
|---|---:|---:|---:|
|0|0|0|0|
|ln 2|.70933782|.69313520|.00001200|
|2|2.03506955|1.99997525|.00002475|

All 4,096 high-dose 64-bin trials per setting passed .005 absolute. At ln 2 and N=10⁶, 2,429 of 4,096 were unresolved. An independent 1% failure in recognizing true matches while keeping the total adds $-\log(.99)=.01005$ to the limiting reading. A zero-boost gate calibrates that loss only when efficiency transfers. The readout also discards direction.

## Exact intensity rival and a way to break it

Change to $a'=1+t+8[t(1-t)]^2(2t-1)$ and $\rho'(t)=\rho(a/a')^4$. Every coordinate intensity is unchanged, including independent thinnings. Couple the two Poisson processes identically. Their order relations, optical incidences, time bins, endpoint scale factors and entire joint count law agree. Even the full proper duration is 1.5 in both. However, their **geometric targets for a constant-density link law** are .834576 and .789912. The unknown-density link law samples $\rho' a'^4$ and is therefore observationally the same as before. No estimator seeing only those records can recover the geometric target in both models. A midpoint independent phase clock reads .625 versus .583333 in the two histories, and its properly timed radar ratio also differs. This conditional test assumes a genuinely independent frequency standard. A varying standard can defeat it.

The reconstruction estimates H by the end of the ray, given access to all needed records. It does not arrange those data at a remote receiver in time to change the same pulse. A feed-forward implementation would require earlier calibrated history, communicated tags and a causality check. A fundamental metric matching the complete recording process remains viable.
