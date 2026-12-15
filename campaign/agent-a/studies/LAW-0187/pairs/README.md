# Neutral pairs · How a free box can mimic binding

**Half the primary short-basis estimates lie more than .01 below the exact unbound threshold.** These are noiseless free correlators. Backward propagation produces the effect. A true total momentum helps, but finite-volume sharing and the temporal boundary both matter. A free positive control using explicit momentum partitions and eight temporal phases recovers the input speed parameter within $1.6\times10^{-8}$ on all 24 nonzero box, momentum and period combinations. This is a calibration of a specified model. It supplies no interacting pole.

[Protocol](protocol.md) · [Proof of the free minima](certified.txt) · [Short operators](score.txt) · [Partition operators](shell.txt) · [Production windows](match.txt) · [Rivals](rivals.txt)

## Physical momentum and exact thresholds

Use the [positive face rule](../../LAW-0186/cells/README.md) in the trivial background. Take two complex flavors of the **same unit charge** so that flavor exchange excludes annihilation. Unless indicated, each has $m=.1$, $h=.25$, $K=6h=1.5$, and axis probabilities $q_i=2/3$. The coarse inverse with temporal frequency $w$ is

$$
B(k)=\prod_{i=1}^3(1-q_i\sin^2(k_i/2)),\quad
H=m^2+K(1-B)+d(1-\cos w),\quad d=KBq_t/2 .
$$

Thus $E=\operatorname{acosh}(1+[m^2+K(1-B)]/d)$ and $Z=1/(d\sinh E)$. The free periodic line at separation t is $Z P_E(t)$, where

$$
P_E(t)=\frac{e^{-Et}+e^{-E(T-t)}}{1-e^{-ET}}.
$$

The fine Wilson photon in the same coarse units has energy $4\operatorname{asinh}\sqrt{\sum_i\sin^2(P_i/4)}$ on its low branch. Neither exact energy is linear throughout the box.

For displacement r use the directed product

$$
O_r(P)=L^{-3/2}\sum_x e^{-iP\cdot(x+r/2)}
  \bar\phi_2(x) U(x,x+r) \phi_1(x+r).
$$

The transport runs on the physical half-links. Every factor translates when x shifts, giving total momentum $P=2\pi n/L$. The phases from gauge transformations at the two endpoints cancel. The plus combination of opposite displacements divided by $\sqrt2$ has free form factor $f_r(k)=\sqrt2\cos[(k-P/2)\cdot r]$. For the local operator use $f_0=1$. At fixed P the two lines carry k and $P-k$. With ordinary common boundary twist $2\pi\theta$, the first line has $k=2\pi(j+\theta)/L$ and the returning line has the opposite twist. The free Wick matrix is

$$
C_{rs}(P,t)=L^{-3}\sum_k f_r(k) f_s(k)^* Z_a Z_b P_a(t)P_b(t),
\qquad a=E_1(k),\quad b=E_2(P-k).
$$

The lowest free level visible to the local operator is $\min_k(a+b)$. [certify.py](certify.py) enumerates every periodic partition, groups exact cubic reflections, permutations and constituent exchanges by sorted absolute momentum labels, and proves strict separation of every other orbit with 160-bit Arb interval arithmetic. This supports the minimum even where equal sharing fails.

| L | rest | 100 | 110 | 200 | 220 |
|---|---:|---:|---:|---:|---:|
| 4 | .399336 | 1.779468 | 2.449334 | 2.842207 | 4.118471 |
| 6 | .399336 | 1.265619 | 1.697971 | 2.131903 | 2.996606 |
| 8 | .399336 | 1.010071 | 1.329307 | 1.620806 | 2.259279 |

The 100 and 110 levels place one constituent at rest. The 200 and 220 levels share equally on sides 6 and 8. At side 4 their endpoint partitions win again. At identical physical momentum the L=4 110 threshold exceeds L=8 220 by .190055. A point-particle estimate $\sqrt{E_{pair}(P)^2-E_{pair}(0)^2}/|P|$ would return 1.14152 for L=8 110 and 1.00102 for 220, despite identical dynamics.

## False binding and an exact temporal control

Multiplying the two periodic line numerators produces two coshes about $T/2$. Their frequencies are **a+b and a−b**. In particular, the cross term for equal energies is constant. At fixed distance from the temporal midpoint, increasing T need not reduce its relative weight. For example, on L=8 at rest, the four-operator raw effective energy one step before the midpoint is .28955 at T=12 and .28872 at T=24. The exact threshold is .39934.

Give both flavors a common temporal boundary phase u. In the image representation the two oppositely directed lines acquire phases $e^{-inu}$ and $e^{imu}$ for integer windings n and m. Averaging u uniformly leaves exactly the equal windings. Thus the replacement in the free pair matrix is

$$
P_a(t)P_b(t)\longrightarrow
\sum_{n\in\mathbb Z} e^{-(a+b)|t+nT|}=P_{a+b}(t).
$$

The coefficient also changes. Simply dropping the two cross terms would keep the wrong denominator. Averaging J equally spaced phases retains differences divisible by J. For J=8 the maximum free relative weight discrepancy over all periodic test modes and lags was $4.22\times10^{-7}$ ([audit.txt](audit.txt)). The frequency-sum and direct position-space Wick tests agree with the analytic formulas within $10^{-10}$, including nonzero twist in the frequency test and unequal masses in the orbital test.

In an interacting ensemble, changing only valence boundary phases keeps the sea fixed. It can test winding sensitivity. Paths can interact, and thermal neutral transitions can remain even at equal winding. The exact free reduction is specific to factorized lines. In particular this artificial average does not implement a fully dynamical change of the state.

## Which measurement can recover the input?

For a scalar projected correlator use $E_{eff}(t)=\operatorname{acosh}[(C(t-1)+C(t+1))/(2C(t))]$. No exponential is fitted. Compare the local channel, the 4 by 4 matrix adding three symmetric unit displacements, and the 7 by 7 matrix also adding three double displacements. Whiten $C(1)$ after removing eigenvalues at most $10^{-11}$ of the largest. Freeze the largest generalized eigenvector of $C(2)v=\lambda C(1)v$ and evaluate its projected correlator at centers 3 and $T/2-1$. The columns in [score.txt](score.txt) include the numerical ranks. This matters for short periodic sides and midpoint phases.

After equal-winding projection a fixed vector gives a positive mixture with squared overlaps. The adjacent ratio is then a weighted average of $\cosh(a+b)$, bounded below by the threshold cosh. The raw ratio can be smaller. At L=8, T=24, center 11 the four-operator estimates illustrate the two distinct biases.

| Ray | True minimum | Raw | Equal winding | Threshold fraction after projection |
|---|---:|---:|---:|---:|
| 110 | 1.32931 | 1.18735 | 1.33391 | .98669 |
| 220 | 2.25928 | 2.20384 | 2.33856 | .65686 |

To estimate the **input gradient ratio** c, invert the exact box minimum with $q_s=(2/3)c^2$ for both lines while holding $q_t,m$ fixed. This is monotone for nonzero P because every partition has at least one nonzero spatial momentum. [pair.py](pair.py) returns an undefined result outside the search range, .01 to $\sqrt{1.4999}$. This is a diagnostic under the posited action, distinct from a physical pole-speed determination. At the two centers, on 110 and 220, across three L and two T, only 4 of 24 raw estimates and 8 of 24 equal-winding estimates with the four operators land within 1% of one. Twelve raw estimates fall more than .01 below the level. No such violation occurs after the projection.

**A stronger free control.** Let k₀ be zero or, when allowed, P/2. Sum the directed operators over all displacements with coefficients $L^{-3}\sqrt{n}\cos[(k_0-P/2)\cdot r]$, with n the number of distinct momenta among k₀ and P−k₀. Discrete orthogonality leaves exactly these n modes with amplitudes $1/\sqrt n$. [shell.py](shell.py) performs the transform and verifies the support. On links one would transport each displacement, for example by averaging all shortest paths with a fixed antipode convention. Free transport is unity. The known kinematic minimum selects the threshold trial in this calibration. At T=12,24 and the last interior center the eight-phase control recovers c with maximum absolute error $1.51\times10^{-8}$ across 24 nonzero cases. The uncorrected L=8 110 trial gives 1.18454 instead of 1.32931 at either period.

In an interacting study retain **both** trial classes, a local source and several orbitals in one matrix. Use independent histories for the variational choice and comparison, enforce a stable retained rank, and propagate their covariance. Test period, symmetric twists, repeated physical momenta, dressing, and charged and pair energies on the same state. A level below a free bare threshold cannot by itself establish binding. Interactions change constituent self energies, finite-volume scattering energies and wrap effects. A stable bound level requires controlled interacting thresholds and volume dependence. Even that level would measure a neutral dispersion.

## Independent production check

[match.cpp](match.cpp) runs the actual [measurement routine](../mobile/measure.cpp) on trivial links with a displaced source. [match.py](match.py) uses the independent free spectral sum above. All five matter channels agree to $10^{-7}$ absolute at every measured lag, for L,T of (4,12), (4,32), (6,12), (6,18), (8,12), and also with **both** valence masses .3 at T=12. The z-oriented raw matrix uses $f_z=2\cos k_z$, a known rescaling of the normalized symmetric operator. At U=1 the static and Coulomb line completions both give the free scalar line. This agreement tests factors and indices. It does not test an interacting charged spectrum.

In [match.txt](match.txt), columns after L, T, ray, m and center are single energy, photon energy, exact pair threshold, raw local, symmetric z, two-channel variational, equal-winding local, and threshold minus raw local. For L=4 100 at center 3, a spurious positive binding .07313 at T=12 becomes −.00505 at T=32. For L=8 T=12 110 at center 2 it is −.31898. The signs change without any force. A common additive offset a on each single line would further shift an inferred binding by 2a.

## Rivals on the same dispersion

[rivals.txt](rivals.txt) enumerates the following alternatives. They change actual hypotheses, and are separate from the production ensembles.

* **Valence tilt.** Increase all three spatial probabilities from 2/3 to .96, keeping the temporal rule fixed. The L=8 110 threshold moves from 1.329307 to 1.566487. The same threshold inversion correctly returns 1.2. At small momentum the squared coefficient in $E^2$ is $(E_0/\sinh E_0)(1+m^2/K)q_i/q_t$. The equal-axis free massive value gives speed 1.00000439, close to the leading massless value one. That cutoff correction is included.
* **Permuted species.** Assign .96 to exactly one of the four axes per species and 2/3 to the rest. The whole set is invariant under axis exchange, and the sum of quadratic forms is isotropic. With a selected continuation axis the four branches differ. A spatially enhanced branch has speed 1.200005 along its distinguished axis. The temporally enhanced branch has rest .166474 and speed .834180. At L=8 110 their same-species thresholds, in x,y,z,t order, are 1.453286, 1.453286, 1.329307 and 1.121937. In the equal-weight unresolved sum of their projected matrices the four-operator estimator drifts from 1.39204 to 1.17396 between centers 3 and 11 at T=24. Trace isotropy is insufficient.
* **Mobile compensator.** With one fixed .1 mass, the second mass .1, .3, 1 and 20 gives L=8 110 thresholds 1.32931, 1.46016, 2.29871 and 7.78460. Even infinite bare mass at fixed stencil leaves the second line's dispersion above rest equal to $-\log B(k)$. After its rest subtraction the limiting 110 minimum is .405132. A genuinely flat static band can absorb any momentum at zero cost and leaves .199668. A fixed anchor is a different operator again, with a relative momentum label.
* **Twist.** A common spatial half-turn along x moves L=8 100 from 1.01007 to .88110. Half-turns along x and y move 110 from 1.32931 to 1.18043. These are allowed momentum-sharing effects without binding.

## Charge conjugation and the torus

For a separate global choice impose $\phi(x+L\hat x)=\phi(x)^*$ and conjugate the links across that seam. At U=1 the real component is periodic and the imaginary component antiperiodic along x. The normalized C-even flavor product is an equal mixture of the two real-real and imaginary-imaginary contractions. Its integer-momentum threshold is the lower of the periodic and x-half-twisted levels. At L=8 it is .88110 for 100 and 1.32931 for 110. C-odd modes including the photon have half-integer x label. The C-odd antisymmetric link current has squared form factor proportional to $\sin^2[(k_i-l_i)/2]$ with one periodic and one antiperiodic constituent. For total label (1/2,0,0) the first allowed x and y thresholds are .64022 and 1.71117. The free low photon branch there is .39144. Identical labels cannot be assumed across the two boundary problems.

All local representations above have unit charge. Summing Gauss law over transverse planes on a periodic box telescopes to zero net charge. A sign seam instead gives twice the seam flux. A unit source is allowed in that reduced **real** flux problem with half a flux unit. With integral electric flux and the unmodified constraint at every site, only even total source survives that equation. Conjugation retains constant gauge transformations ±1. Projecting this entire subgroup excludes odd states. Allowing a global parity sector, altered flux quantization or background sources requires an explicit global prescription. These kinematic tests do not construct a physical odd-charge sector.

The periodic Coulomb inverse also has a missing uniform mode. With $\nabla a=a_x-a_{x+i}$ and its adjoint divergence, a point-source longitudinal field has divergence $\delta_x-1/L^3$. In the unwrapped theory the phase $e^{-i\Delta^+\mathrm{div}A}$ cancels local gauge rotations and leaves their slice mean. A neutral equal-time pair cancels that mean. A single line between slices needs a residual completion. The production choice uses the phase of the sum of dressed temporal links, which transforms by the difference of the two remaining phases. Its product closes the correlator, depends on that prescription, and would be undefined for a vanishing sum.

[torus.py](torus.py) independently tests compact issues. Applying the Poisson recipe directly to principal link angles on a pure gauge gives nearly maximal spurious relative phase distance, close to 2. A rooted transport to every site makes the new links invariant before taking principal angles. The same Poisson map on these links, with the tree endpoint factor, transforms only at the root. It agrees with the weak-field neutral dressing when the lift avoids branch cuts. On broad random phases changing coordinate path order moves relative phases by nearly 2. This is a separate diagnostic from production Coulomb relaxation. For L=6,8 even the trivial orbit admits a winding stationary copy with constant link phase $2\pi/L$ in x. The negative gauge-functional Hessian is a weighted Laplacian with strictly positive weights modulo constants, so both this copy and the flat one are local maxima. A small gauge-fixing residual alone cannot prove uniqueness.

## Scope and replay

Run `bash pairs/replay.sh` from LAW-0187 with the parent requirements, Lean 4.19 and g++ with C++17. [Checks.lean](Checks.lean) proves the finite positive-mixture bound after clearing denominators, phase and twist identities, alias exclusion in the stated window and the binding shift. [checks.py](checks.py) checks the polynomial implications and plane-summed Gauss constraints with Z3. The numerical interval proof covers the stated free minima. None certifies equilibration. The production-window and dressing tests extend the [original plan](protocol.md) in response to the added charged-line comparison. No interacting data enter this report.

**Time.** The cosh formulas use the supplied Euclidean transfer direction, period and integer steps. They derive no physical clock. **Distance.** Relative displacements and total momentum use the given translation group, incidence and volume. They supply no emergent spatial metric. A fundamental metric with the same records remains possible.
