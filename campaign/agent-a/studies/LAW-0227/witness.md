# How to distinguish the hidden power route

[Protocol](plan.md) · [Exterior intervals](outer.csv) · [Internal intervals](cut.log) · [Arb](scans.py) · [Countermodels](tests.log)

## An exterior differential phase

**Proposed independent record.** The internal experiment probes only a part of the stress distribution. Replace the source for a separate preparation by a fresh coherent polygon with n packets at either 2L or 4L, centered on the entire meter system. The nominal total probe momentum is E/2, the nominal counterpropagating sheet momentum is 2p. Equal amplitudes in the two radial branches, undoing their translations, then measuring a calibrated sign gives mean sin of the outer-minus-inner phase, with sign chosen positive for attractive coupling. This observable differs from the earlier half difference of two separately centered signs. No common azimuth is needed for the bound. Independent preparation, readout and phase reference are needed.

For a point z interior to a circle of radius r, the angular average of log|r exp(iφ)−z| is log r. Consequently the ideal differential phase is gχ regardless of the internal arrangement, including a superposition of arrangements after tracing the meter. This is the integral of the radial flux law for the same transverse Poisson constraint. Positive weights and enclosure turn it into a finite, worst-case test.

**Analytical.** Work in units a and assume the whole sheet, including the disk kernel, is within D=L+w+.002+d. Put x=D/(2L), C(t)=−log(1−t), Aₙ(t)=C(tⁿ)/n. Each opposing momentum and each packet of the exterior probe can differ fractionally by h from its calibrated weight. The ideal phase uses their nominal totals. With λ=χ/log 2, a bound on the error divided by g is

    δ = λ { (2h+h²)log 2 + (1+h)[Aₙ(x)+Aₙ(x/2)
          + h(C(x)+C(x/2)) + (1+h)(C(w/(2L−D))+C(w/(4L−D)))] }.

The first term controls total normalization. The polygon product controls the two angular remainders, independently of orientation. Unequal weights cost at most h times the largest absolute log remainder on each rail. Translating each probe spot by at most w gives the final two terms. Positive convolution and summation over interior points preserve these bounds. The sine is 1-Lipschitz. Hence full signal ≥sin χ−δ and half signal ≤sin(χ/2)+δ/2. These are conservative envelopes, possibly outside the physical interval.

| n at L=16, h=.001 | Full lower limit | Half upper limit | Decision at 10⁴ attempts |
|---:|---:|---:|---|
| 1 | −.6280 | 1 after clipping | Open |
| 2 | .5938 | .6362 | Open |
| 4 | .8359 | .5151 | Separated |
| 8 | .8614 | .5024 | Separated |
| 16 | .8621 | .5020 | Separated |

There are 45 successes in 75 designs at that exposure. A change in the *total* participating energy can exactly imitate a changed g. Even matching the integrated power at a distant port fails if it misses rays crossing this sheet. The exterior bank has to be enclosed and independently calibrated. A power carrier entangled with the exterior branch, an unobserved external field, unbounded negative stress or a setting-dependent decoder reopens the ambiguity. The independent probe needs its own support audit. It does not solve the regress of untrusted instruments.

## Statistical contract

For each of M attempted preparations record ±1 or zero for silence. With known, outcome-independent efficiency η=.8 the sign divided by η has expectation μ. For a single experiment use radius e=√[2 log(80)/M]/η, from Hoeffding. It covers two setting means simultaneously with at least 95% probability by a union bound. The same radius covers the half difference in the internal design. Require prediction gap >2e to exclude the other composite hypothesis on the coverage event. The exterior single-sign test uses this same conservative radius. At M=10⁴ and 10⁶, 2e is .074011 and .007402 rounded up. All guarantees are per preselected design. Angular averaging over coherent packets is inside each launch, not M independent repetitions.

For iid signs with silence, information per launch on g is η(∂g μ)²/(1−μ²), giving ηχ² in the ideal exterior phase model away from extrema. On the tested branch the ideal map is invertible. For observations invert |μhat−sin(gχ)|≤e+gδ over the stated coupling interval, retaining all branches if widened. Only g times the incident energy product is identifiable without normalization. Unknown visibility is another confounder. [Selective-loss witness](solve.log) turns p₊=.75 into .8 among clicks at .8 total efficiency using retention probabilities 64/75 and 16/25. Parameter inference fails if such loss is allowed.

## When an internal measurement is enough

**Independent mathematical attack and sufficient condition.** Consider the parent signed internal statistic with rival g=.5, source momentum ≤1.5E and arbitrary source recovery. At the incoming cut require a product of the source (including all retained auxiliaries) and the joint meter with power. Require that the full joint distribution of the power configuration Z and the active total P is identical in the two settings. Z includes every traced crossing position and energy other than the active meter. No downstream meter output can reach the source. At fixed P require the prescribed active marginal, a uniform polygon angle, centered iid Cartesian offsets and individual weights within h of p/N independent of the angle and offsets. Arbitrary correlations of those variables with Z are allowed. No power magnitude cap is needed here.

Trace the meter and purify both source mixtures using a shared Z,P and two conditional draws of active configurations. This works also for a quantum meter because only the diagonal distribution enters this partial trace. The power phase cancels pointwise. Conditional on a source configuration and P the relative mean active phase lies in [0,2c], with l=.75λ(1+h), c=l log(2)/2. Indeed the circle log difference lies between 0 and log 2 after averaging the common offset law. The centered rms is bounded by

    v=l[(1+2⁻ᴺ)π/(√12 N)+2hπ/√12+2(1+h)w/(√(6N)d)].

For a point at radius s, the two full-weight Fourier norms sum to at most (q₁ᴺ+q₂ᴺ)π/(√12 N), with qᵣ=min(s/r,r/s). Between the two radii the sum is convex in log s, so its maximum occurs at either endpoint, giving 1+2⁻ᴺ. Positive common offset and disk convolution preserve the estimate. Bound each unequal-weight residual by h times the single-point log norm. The iid offsets add the last term by the gradient bound. Conditional draws may have different azimuths. The triangle inequality needs no independence across rails.

Center the difference by c. Expanding exp(iu) about each conditional mean leaves absolute expectation error ≤v²/2 because the linear part vanishes. Real overlap is at least cos c−v²/2. The signed-source ceiling is √[1−max(0,cos c−v²/2)²] for c≤π/2. If each actual preparation lies within trace distance ε of an admissible preparation, add 2ε by contraction. This is a sufficient isolation requirement, not a consequence of separate marginal tests.

For the honest lower bound start at .4999729 by the parent's angular estimate. Subtract λ(2h+h²)log[(6+2w)/(1−2w)] for the visible differential spectral error and twice the [parked bound](copy.md) at j=.002. The power bank is parked under both settings for this comparison. At h=.001 the ceiling is .407231 and the floor .492656, leaving .01141 after 2e at 10⁴ attempts per setting. At h=.01 that exposure fails while 10⁶ passes. The co-routed example violates the joint distribution premise.

## Why separate marginal calibration fails

**Exact logical rival.** Prepare a degenerate key K uniform on twelve labels shared by source and meter before the fresh choice b∈{0,1}. The source stores K in an internal degree of freedom. The power path is j=K+b modulo 12. Its marginal is identical for either b. For source centers 0 and 4, put one power packet of P=2p at xⱼ=4/(1+exp(−δⱼ/k)), k=4gGEP, δⱼ=2πj/12 reduced to [−π,π). Its differential phase is k log[xⱼ/(4−xⱼ)]=δⱼ. Correct the reference phase locally on the meter. Subtract δK locally on the source branch. The remaining controlled phase is bπ/6, precisely the missing half of the ideal π/3 twist at g=.5. Inverting the controlled cyclic shift restores the key on both coherent input branches. No post-contact message is needed. The joint coincidence j−K exposes the setting. This uses a separate logical point-source calibration, higher support budget and local phase controls.

[Tests](tests.py) verify the phase identities including wraparound. At P=2p the closest ray is 4/9 from a source center. For compact isotropic independent radii w and fixed energies, mean path phase errors vanish by harmonicity. The averaged source coherence cost is at most 2[k C(2w/(4/9))]²<.000374. This last estimate concerns source visibility alone. Exact logical erasure with moving finite-width packets has not been proved.
