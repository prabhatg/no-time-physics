# Can four detector paths distinguish an interaction range from a delay?

[Design fixed before the simulation](orderplan.md) · [Replay](order.py) · [Results](order.log) · [Order geometry in 0373](../LAW-0373/order.md) · [Density challenge in 0374](../LAW-0374/red.md)

**One static contrast and one propagating tone predict the subthreshold attenuation and a second, wrapped phase.** The prediction is independent of distance calibration. Extracting the inverse range and propagation speed separately requires more records. Even exact agreement at all four sampled frequencies admits a causal instrument with no scalar particle.

## Preparation and observables

Place two receivers a distance d apart, with a source a distance r beyond each end of the line. The two near paths have length r and the two far paths r+d. The symmetric placement, rest frame, source identity, common drive ratios at emission and a linear readout of the potential are assumptions. Source contributions must be distinguishable, for example by repeating the measurement with each source switched on separately and keeping receiver response stable. This model does not recover the path lengths of arbitrary guides.

Take the outgoing steady response to a point source for the operator $v^{-2}\partial_t^2-\nabla^2+\kappa^2$. For a positive angular frequency $\omega$ use the convention $e^{-i\omega t}$ and

$$
F(x,\omega)=\frac{e^{ikx}}{x},\qquad
k=\sqrt{(\omega/v)^2-\kappa^2},\qquad \Re k,\Im k\ge0.
$$

The radial equation for xF outside the source is $(xF)''+k^2(xF)=0$. The static limit is the Yukawa **potential**. See [0374 for its distinction from force](../LAW-0374/bounds.md) and [dispersive propagation of massive waves](https://arxiv.org/abs/2205.15878). Here v is the limiting speed relative to light. The gap is $\omega_*=v\kappa$. Only in the luminal relativistic case, with $c=\hbar=1$, is the inverse range directly the rest mass. The speed scan deliberately relaxes that hypothesis. Neither the launch instant nor an actual wavefront is timed in this experiment.

Each complex mean is $Z_{ij}=.45 S_i D_j F(x_{ij},\omega)$. Unknown source and receiver factors include arbitrary phase shifts, gains, launch and electronics delays. For two independent quadratures with known signs use four Poisson totals, means $B(1±\Re Z)$ and $B(1±\Im Z)$. They are nonnegative throughout the support. Take the two signed differences as one complex datum. At DC these represent a carrier measurement of a static contrast. This is an ideal phase-sensitive counting model. No physical efficiency or environmental noise model was derived.

Take the complex cross ratio

$$
R=\frac{Z_{11}Z_{22}}{Z_{12}Z_{21}}
=\left(\frac{r+d}{r}\right)^2 e^{-2ikd}.
$$

The cancellation is a version of [closure measurements](https://arxiv.org/abs/1910.02062). It is exact for the means. Noise in the common low tone couples the resulting estimates. Scores sample the raw counts together. The cancellation works separately in each band, even if the source and receiver calibrations change with frequency. A delay specific to a source-receiver pair need not cancel. The omitted static acceleration factor, asphericity, changes of shape between exposures and coherent backgrounds can also spoil the cancellation.

## Independent time and distance tests

Each count is over the untagged events of a designated open interval in flat 3+1 geometry, with homogeneous proper intensity and mean $B\tau^4$ in hidden generator units. One reference duration is the unit. Independent copies of this same reference are required. Prepare temporally separated blocks and use two independent colors for the overlapping spatial intervals. The reader receives counts and roles only.

* **Time.** For tones E, L, H below threshold, above threshold, and higher still, count a tagged fraction $1/m_j$ of a period with $m_j=16,4,1$. Read $T_j=m_j(N_j/N_T)^{1/4}$. This needs reproducible subdivisions and stable drive frequency. There is no known launch spacing in seconds. No spatial or signal count enters.
* **Distance.** Two simultaneous, incomparable receiver tags have a past anchor directly beneath one of them in the rest frame. Count upright U and slanted X from this anchor, with common unknown chart span s. Their squared durations are $s^2$ and $s^2-d^2$. With a fresh reference W read $d=[(\sqrt U-\sqrt X)/\sqrt W]^{1/2}$. This needs no period mark, flight time or interaction. It uses timelike order volumes and supplied alignment. In [0373](../LAW-0373/order.md) more general anchors required a larger Gram reconstruction.

Both yield relative quantities in a common reference unit. Simultaneous readout here means eventual collection in a common future. The data cannot predict an arbitrary decision to change the apparatus. A fixed fundamental spacetime with the same counting law is fully allowed.

## Fit and withheld records

Fit only the static and low response records. Take

$$
h=\tfrac12\log |R_0/R_L|=\kappa d,\quad
p=(-\arg R_L/2)\bmod\pi=k_Ld,\quad
u=\sqrt{h^2+p^2}=\omega_Ld/v .
$$

This uses a supplied coarse branch restriction $0<k_Ld<\pi$. The high phase wraps at least once in every generated case. From the independent count data infer $\kappa=h/d$, $v=2\pi d/(T_Lu)$ and $\omega_*=2\pi h/(T_Lu)$. A period error changes the gap while a pure distance calibration error changes the inferred range. Both can affect v. No calibrated speed is supplied. A group velocity $v^2 k/\omega$ would be a dispersion-model prediction.

Before generating the held-out response events predict

$$
\tfrac12\log|R_E/R_L|=\sqrt{h^2-(u T_L/T_E)^2},
\qquad
\arg R_H=-2\sqrt{(u T_L/T_H)^2-h^2}\pmod{2\pi}.
$$

These two predictions use only period **ratios** and training responses. They cannot validate the length scale or even a common period stretch. If the low branch is unknown, the evanescent reading can instead constrain u through the first identity, at the cost of losing that holdout. Near the threshold or for extremely small E the inversion needs its own noise study.

The rival gives the static law freely and fits the low phase with a pure differential delay on the chosen branch. Its predicted high phase is $-2p f$ with $f=T_L/T_H$. The unwrapped gap from the scalar prediction is

$$
2d(k_H-fk_L)=\frac{2d\kappa^2(f^2-1)}{k_H+fk_L}.
$$

Arb at 160 bits bounds the noiseless gap between .4038 and 2.811 radians on the parameter box. The low-phase branch matters. An unconstrained differential delay can add integer cycles at L, changing the H prediction.

## Scores

4096 independently drawn histories are each used in four paired settings. Scale the periods alone by a, the device dimensions alone by b, or both, keeping the pole fixed. Success requires each period and distance within .5%, all three fitted parameters within 2%, E log contrast within .02 and H circular phase within .05 rad. Each entry counts successful histories. Every response block uses 64B mean quadrature events in addition to order counts, so the top budget already costs 64 billion response events per run. These are compressed synthetic totals.

|a|b|Joint at B = 10⁴|Time at 10⁶|Length at 10⁶|Three parameters at 10⁶|Joint at 10⁶|Joint at 10⁹|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1|9|4096|4096|3572|3371|4096|
|1.04|1|9|4096|4096|3570|3345|4096|
|1|1.05|8|4096|4096|3484|3192|4096|
|1.04|1.05|13|4096|4096|3467|3157|4096|

The delay rival scored zero for H throughout. The [log](order.log) includes 95% familywise Clopper–Pearson intervals with Bonferroni adjustment over 96 rates. Each perfect high-budget cell has lower endpoint .997987 and each zero has upper endpoint .002013. Simulations and quantiles use floating point. At the lowest budget both change flags were correct in 4085, 4085 and 4082 histories for the three perturbations. The primary no-change classification compares the reference with itself and is trivial. A **post-score** independent null repeat gave 4083, 4096 and 4096 correct across the three budgets. That repeat is descriptive only.

## Two exact scale ambiguities

1. **Different local recording rates.** Use separated calibration regions, normal intensity at both references, and smooth plateaus with relative intensities $a^{-4}$ on the period intervals and $b^{-4}$ on the spatial intervals. Let $T'=aT$, $(r',d',s')=b(r,d,s)$, $\kappa'=\kappa/b$, $v'=bv/a$. Then every order summary has the same mean. The wave numbers scale as $1/b$, the source amplitudes scale by b to undo radial dilution, and the launch and receiver delays scale by a. Every complex mean agrees. This is equality of the conditional data laws, without imposing a known distribution of gains. The code checks a witness with $v=.88$, including a clock change alone and a ruler change alone. The unequal rescalings use freedom in v. Fixing v independently forbids them in this construction. Extra records joining the regions could expose this alteration.
2. **Full order, even for luminal propagation.** In the luminal submodel write $g'=Ω^2η$, $ρ'=Ω^{-4}ρ$ for any smooth positive Ω. All causal comparisons and the entire Poisson measure agree. For signature $-+++$ take the conformally coupled equation with transformed inverse range $\kappa'=\kappa/Ω$. Direct substitution using $R'=-6Ω^{-3}\Box_ηΩ$ gives

$$
(\Box_{g'}-R'/6-\kappa'^2)(Ω^{-1}\phi)
=Ω^{-3}(\Box_η-\kappa^2)\phi .
$$

Transform the drive by $Ω^{-3}$ and the field readout by Ω. A bump between receivers away from the stations changes the g slice length with all local readouts unchanged. A temporal bump restricted to an oscillator worldline neighborhood away from the length slice can instead change its g proper span if the oscillator rates per g duration transform inversely. In this second construction the marks track the common effective metric. It permits a spacetime-dependent mass and transformed material standards. It does not exhibit two different constant-mass, minimally coupled actions in fixed material units. Compare [0374 on changing frames](../LAW-0374/units.md).

## A causal imitation without a pole

Added after the primary scores. Fix $d=.8$, $r=.85$, $\kappa=.75$, $v=.88$, with tones .36, 1.4 and 5.1. For each path length x replace the field by seven signed taps delayed by $x+j$, $j=0,\ldots,6$. These are causal relative to light. Choose the six-degree polynomial in $z=e^{i\omega}$ interpolating $F(x,\omega)e^{-i\omega x}$ at DC and both signs of all three frequencies, extending F by complex conjugation. The nodes are distinct and conjugate pairing makes the coefficients real. This finite impulse response has no propagating scalar pole. All four sampled bands match exactly, including individual channels. The code checks the coefficients with complex balls and finds the absolute difference in R at the extra frequency 1 is **4.60796**. This imitation uses tuned path-dependent active electronics. It is no prediction of a passive device. More taps could fit an enlarged finite list. Independent constraints on path response, or a frequency selected after the device is fixed, remain essential.
