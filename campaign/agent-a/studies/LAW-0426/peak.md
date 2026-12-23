# How little can a transient channel be occupied?

A successful return can erase all endpoint evidence of occupation. This extension, developed after the [initial gate](gate.md), asks a stronger question. Suppose the active population **throughout** the operation, averaged over the two equally likely letters, never exceeds r. How much integrated coupling S does a perfect bit require?

Use the same finite-dimensional assumptions and cost as [the main result](bounds.md). We allow piecewise smooth controls, including a change in control during the operation. The cap concerns a counterfactual measurement on independent preparations stopped at each requested moment. It is not a continuous observation model.

|Maximum permitted active population|Sector-preserving readout|Return required|
|---|---:|---:|
|100%|1.360350|2.077968|
|43.75%|1.484263|2.077968|
|10%|2.611100|2.866005|
|1%|7.893350|7.972087|
|0.1%|24.848892|24.873735|

The entries are minimum S, not probabilities. A 1% cap multiplies the necessary return budget by about 3.84. As r decreases to zero both columns grow as $\pi/(4\sqrt r)$. At exactly zero occupation no finite action suffices in this model.

## Derivation

Write $X=\cos u(\cos\phi,\sin\phi)$ for the pair of amplitudes in the disk proof. The actual active probability is $\sin^2u$. The speed inequality becomes

$$
(u')^2+\cot^2u\,(\phi')^2\le1 .
$$

The polar angle does not change on a stationary outer arc. At a zero of X, reaching the center from the boundary costs at least π/2 and returning costs at least another π/2. Such paths do not improve the optima below. Otherwise work on the open portions and extend by continuity. The radius angle u is absolutely continuous, as also follows from the norms of the P and Q parts of the underlying state.

Exact return with a perfect bit needs a boundary-to-boundary angular displacement $a=\pi/4$. A perfect sector-preserving guess needs zero wrong component at the end. Reflect this disk path across the correct axis and reverse its order to complete a boundary-to-boundary path through $a=\pi/2$ with twice the cost and the same cap. This is a lower-bound construction in the mathematical disk. It requires no physical reversal.

Let U be the actual largest u, with $m=\cot U$. At each point Cauchy–Schwarz gives

$$
1\ge \sqrt{1-m^2\tan^2u}\,|u'|+m|\phi'|.
$$

The path must ascend and descend. Integration gives the full arc cost at least

$$
2\int_0^U\sqrt{1-m^2\tan^2u}\,du+ma
=\pi\sqrt{1+m^2}-(\pi-a)m.
$$

For $m>0$, substitute $m\tan u=\sin v$ and use $\int_0^{\pi/2}(m^2+\sin^2v)^{-1}dv=\pi/(2m\sqrt{1+m^2})$ by a tangent substitution. At m=0 take the limit. Minimize the convex expression over $m\ge\sqrt{(1-r)/r}$. The unconstrained minimum has $m/\sqrt{1+m^2}=1-a/\pi$. Set

$$
R=\min\{r,1-(1-a/\pi)^2\},\qquad
S_{\min}=\frac{\pi-(\pi-a)\sqrt{1-R}}{b\sqrt R}.
$$

Use $(a,b)=(\pi/2,2)$ for a sector-preserving guess and $(\pi/4,1)$ for return. At the unconstrained minimum the respective **necessary peak** probabilities are 3/4 and 7/16. For example, there is no perfect protocol with exact return at $S=\pi\sqrt7/4$ that keeps the bit-averaged population strictly below 7/16. The midpoint is where the constant-H example attains its peak. The peak lower bound by itself does not identify that time in every implementation.

## Construction reaching the cap

In a coordinate system starting on the first axis, let a unit direction d rotate with speed $m=\sqrt{(1-R)/R}$. Use the normalized real equations $X'=-q d$, $q'=d\cdot X$ with q initially zero. They are a skew generator, hence a unitary evolution with a Hermitian generator after multiplication by i. Use opposite handedness for the two conditioned letters with orthogonal active tags. This is again a supplied joint interaction. The real P vector is the physical state in the two-dimensional receiver plane, rotated from the initial equal superposition for each bit.

1. Follow the rotating solution for $\pi\sqrt R/2$ action units. At the end $q=\sqrt R$, the direction is perpendicular to the P vector and its angular advance in magnitude is $\pi(1-\sqrt{1-R})/2$.
2. Hold q constant by rotating the direction at $-1/m$. The remaining full angular distance is $a-\pi(1-\sqrt{1-R})$. Multiply this by m to get the full time on the boundary of the permitted region.
3. For return, resume the initial control rate m for another $\pi\sqrt R/2$ to bring q back to zero. For sector-preserving readout stop halfway through the boundary segment after step 1 and half the hold. Read any active tag as the correct letter.

The duration equals the bound. External control work has not been minimized. [Numerical check](cap.py) integrates the three real equations separately from the quadrature of the lower bound at fourteen choices of task and cap. [Output](cap.log).

## What an instrument could exclude

A finite set of snapshots alone does not certify a cap. If an independent calibration bounds the local transition norm by $\hbar g_{\max}$ then $|du/dt|\le g_{\max}$. For stop times covering the full interval with maximum distance h to the nearest sample, simultaneous upper limits $r_i$ imply a cap
$\sin^2[\min(\pi/2,\max_i\arcsin\sqrt{r_i}+g_{\max} h)]$.
Include timing uncertainty in h. Independent replicas, stable preparations, detector efficiency and a bound on omitted states are necessary. Lacking the norm bound permits an arbitrarily sharp hidden excursion.

A noisy experiment cannot prove zero error. For any r and an observed action ceiling, $\|X'\|\le\sqrt r$ gives a simple finite-error inequality for either restricted readout,

$$
p_{\rm correct}\le1-\big[\max(0,1/\sqrt2-S\sqrt r)\big]^2.
$$

It is weaker than the perfect-bit result but easy to falsify. For example $r=.01$ and $S\le2$ imply success at most .742843. A higher statistically validated rate would challenge the budget, the sector or receiver assumptions, the input independence, or the dynamics. It would not identify an origin of spacetime. In a system with a calibrated active-state energy increment Δ, the bare energy term $\Delta Q$ has expectation $\Delta\sin^2u$. A binding or control contribution can offset it. No universal heat, net energy transport or absolute time is implied.
