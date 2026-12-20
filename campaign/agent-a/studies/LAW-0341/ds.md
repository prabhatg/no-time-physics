# A curved clock and ruler with one reception

[Agent B #723](https://github.com/prabhatg/no-time-physics/pull/723) · [Design](ds-plan.md) · [Reader and independent sampler](ds.py) · [1,920 trials](ds.dat) · [Diagnostics](ds.log)

The [flat five-count experiment](records.md) transfers to a de Sitter order after changing the map from counts to intervals. Using the flat ruler without this change gives 22.6–32.4% relative RMS error in the three stronger-curvature cases with a principal spacelike geodesic. Its curvature-calibrated counterpart gives 2.31–3.83%. An extra measurement at a true proper midpoint identifies the de Sitter scale within this model class.

## Closed 3+1 overlap law

Use the de Sitter geometry of curvature $H^2$ with unit signal speed. Write $k=H^2/4$. On the chronological past of the marked receiver C use timelike polar distance a and hyperbolic direction v. The embedding in a hyperboloid of radius $1/H$ has a timelike-plane factor $\cosh(Ha)$ along the receiver vector and $\sinh(Ha)/H$ along v. Hence the metric is $-da^2+H^{-2}\sinh^2(Ha)dH_3^2$. Changing radial coordinate to $R=\tanh(\sqrt{k}a)/\sqrt{k}$ gives

$$
ds^2=\frac{-dR^2+R^2dH_3^2}{(1-kR^2)^2}.
$$

This is a conformal chart of C's past. The membership comparisons in the flat calculation still hold. The four-volume measure acquires the factor $(1-kR^2)^{-4}$. Let A and B now denote the chart radii of the two emission tags, corresponding to their proper durations a and b to C. Use $h=\log(A/B)$, $z=e^{-\eta}$ with η the rapidity between rays at C, $r=kABz$, and

$$
T=\frac{1+z^2-2z\cosh h}{1-z^2},\qquad
F(r)=-\log(1-r)-r .
$$

For spacelike tags $0<z<\exp(-|h|)$. The two interval volumes and their intersection obey

$$
V_A=\frac{\pi}{12k^2}F(kA^2),\qquad
V_B=\frac{\pi}{12k^2}F(kB^2),\qquad
V_{AB|C}=\frac{\pi}{12k^2}\left[F(r)+\frac{Tr^2}{1-r}\right].
$$

**Derivation.** Use the bipolar integration of [the flat calculation](records.md). Expand the new radial weight as $\sum_{p\ge2}\binom{p+1}{3}k^{p-2}R^{2p-4}$. The nonnegative terms are integrable for finite A and B in this patch. Before multiplying by the binomial coefficient and power of k, the p-th volume integral is

$$
\frac{\pi(AB)^p}{4p\sinh\eta}
\int_{-\eta}^{\eta}e^{-p|y-h|}\int_\eta^\infty (\cosh x-\cosh y)e^{-px}\,dx\,dy
=\frac{\pi(ABz)^p}{2p^2(p^2-1)}(1+pT).
$$

The inner integral is $[z^{p-1}/(p-1)+z^{p+1}/(p+1)]/2-z^p\cosh(y)/p$. Splitting the outer integral at h gives the stated value. Multiplying back and summing the two geometric series gives the result. Coincident tags give $z=1$, $T=0$ by the equal-radius limit. The p=2 term reproduces the flat result as H tends to zero.

**Inversion.** At known H the individual volumes determine A and B because F increases strictly. The overlap increases with z, since

$$
\frac{d}{dz}[z^p(1+pT)]
=pz^{p-1}T\left[p+\frac{1+z^2}{1-z^2}\right]>0 .
$$

It ranges from zero to the smaller interval volume. Use raw AC and split counts for the two clock readings. For the ruler use the same half-count per disjoint category as in the flat reader and invert the overlap by bisection. The embedding inner product gives

$$
\cos(Hd)=\cosh(Ha)\cosh(Hb)-\sinh(Ha)\sinh(Hb)\cosh\eta
=1-2k\frac{AB(1-z)^2/z-(A-B)^2}{(1-kA^2)(1-kB^2)} .
$$

Take the principal distance if the result lies in [−1,1]. A value below −1 has no connecting spacelike geodesic. An order can still contain both intervals ending at C. The reader reports no distance then. This target differs from a length along an externally selected spatial slice.

## Can the same records determine H?

The first three counts X,Y,Z are independent Poisson counts. A flat geometry matching their means exists because each positive overlap below the smaller volume is attainable. Consequently every one of these three-count laws also has a flat interpretation. For example, H=1.25, a=b=1, η=.8 gives distance 1.14904. Its flat twin gives a=b=.94164 and distance .85222. They have identical X,Y,Z statistics at the same physical intensity.

If the supplied intermediate tag P really bisects a timelike geodesic AC in proper time, add the mean AP and PC counts. Set $t=Ha/2$ and $J(t)=2\log\cosh t-\tanh^2 t$. Their average divided by the mean AC count is $J(t/2)/J(t)$. This ratio is strictly increasing from 1/16 to 1/2. Indeed $J'(t)=2\tanh^3 t$, so the ratio is a weighted average on [0,t] of the strictly increasing function $[\tanh(u/2)/\tanh u]^3/2$ with weight $J'(u)$. The dimensionless product Ha is therefore identifiable in this class. The absolute scale still requires ρ. For the example above the expected AP count is 240.19 versus the flat twin's 201.27. The [nonconstant-curvature rival](records.md) demonstrates why the inference does not extend to arbitrary conformal factors.

## Tests on curved orders

At $N=\rho\pi/24=4096$ generate 384 independent orders per setting. In each conformal diamond first draw flat candidates at the maximum physical volume factor, attained at the emitter, then thin each by the actual local factor divided by that maximum. Two independent draws with the second restricted to B-only supply the full overlap categories. The generator uses no analytic overlap integral. The reader is given counts and calibration, with coordinates withheld. Five mean counts per case were checked against the predictions. The largest discrepancy was 2.024 Poisson standard errors, below the preregistered five. Counts for the split segments are correlated with the whole interval.

|H, b, η (a=1)|Flat AC RMS|Calibrated AC RMS|Calibrated split RMS|Flat ruler RMS|Calibrated ruler RMS|Pooled H estimate|
|---|---:|---:|---:|---:|---:|---:|
|.25, 1, .8|.47%|.38%|1.11%|1.95%|1.60% ± .11%|.26185|
|1.25, 1, .8|5.86%|.49%|1.12%|25.76%|2.31% ± .16%|1.25147|
|1.25, 2/3, 1.1|5.87%|.48%|1.09%|22.63%|3.83% ± .26%|1.26287|
|1.5, 1, .65|8.08%|.53%|1.21%|32.44%|2.42% ± .18%|1.49754|
|1.5, 1, 1|8.04%|.50%|1.18%|0/384 rejected|384/384 rejected|1.49634|

All RMS values are relative. Half-widths are approximate 95% delta-method values. All calibrated distances were available in the first four cases. In the unequal case 78 of 384 individual calibrated distances still missed by over 5%. For the last pair the exact embedding product is −1.46224. A numeric flat distance there is a false positive. At weak curvature the pooled H estimate performed better than anticipated in this draw. Near zero the midpoint ratio has only quadratic sensitivity to H.

**Additional split after the pooled test.** Calibrate H from the first 192 records of each setting. Freeze the fitted value for the other 192 records. The four held-out ruler RMS values are 1.60%, 2.16%, 3.75% and 2.46%. The last case has no reported ruler values. Held-out whole-clock RMS ranges from .41% to .54%. This uses repeated preparations of an identical geometry, a known geodesic midpoint, physical density and the constant-positive-curvature family. The test does not determine a curvature from one generic order.

The supplied assumptions and tag protocol can support a background metric with the same record law. No absolute clock, ruler or de Sitter field equation follows. The positive feedback here is a transfer from volume to two different readings, conditional on the model. No experiment has been performed on the physical universe.

Run `python -B ds.py > ds.log` with records.py present. Each row of ds.dat contains the zero-based case index in table order, trial number, X,Y,Z,U,V. In the last setting NaN denotes an undefined geodesic target. All trials enter the relevant rejection rates.
