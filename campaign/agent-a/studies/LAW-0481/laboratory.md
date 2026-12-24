# A laboratory test that pairs alone cannot settle

This is a design calculation, not a new measurement. Three-particle interference as a way of resolving ambiguities is established. See [Menssen et al.](https://arxiv.org/abs/1609.09804) on triad phase and [Jones et al.](https://arxiv.org/abs/2201.04655) on different internal mixtures at equal pair visibility. The target here is the cycle relation forced by unlimited subdivision of a **central** exchange record. A source-dependent complex triad phase already lies outside that class.

## Two preparations with the same pairs

Start with three isolated tweezers feeding a balanced three-port unitary $U_{jk}=\exp(2\pi i jk/3)/\sqrt3$. Use spin-selected atoms, negligible interactions throughout mixing and detection resolving multiplicity in each spatial port. Introduce calibrated tag modes as **positive controls**. The two settings below are hypothetical apparatus calibrations, not inferred lithium parameters.

* In the first, use pure tags with overlap .8 from the common-component construction in [the physical audit](physical-audit.md). Equivalently realize independent layers whose overlaps multiply to .8. Pair magnitude p=.64 and three-cycle coefficient $t=.8^3=.512$.
* In the second, each of the three sources independently chooses one of two orthogonal tags with probabilities q and $1-q$, where $q=(1+\sqrt{.28})/2$. Then $q^2+(1-q)^2=.64$ but $t=q^3+(1-q)^3=.46$. A third identical spatial output requires at least three orthogonal complete modes.

Vary only tag preparation, with a separate calibration sample for all three pair visibilities and three-body phase. For arbitrary pair magnitudes $p_{ij}$ and real part t of a cyclic overlap, a common output gives the same path amplitude for each permutation. Dividing its squared sum by 3! and summing three ports gives

$$
 P_{\rm together}=\frac{1-\sum_{i<j}p_{ij}+2t}{9}.
$$

At matched p, the first setting gives $(1-\sqrt p)^2(1+2\sqrt p)/9=0.01155556$, the second zero. For unequal real overlaps from independently tagged inputs the first setting has $t=\sqrt{p_{12}p_{23}p_{31}}$ at zero triad phase. The common parity rival gives .12 and fails a disjoint exchange test. Exact full exclusion gives zero at unit p. [Full permutation sums](exchange.py) verify normalization and probabilities for all ten unordered outputs.

## How to run it

1. Randomize input permutations, independent loading, tag settings, switched versus static routes and readout order. Test the same unitary with each input alone. Measure two-body interactions, cross talk and triple-detection efficiency using distinguishable calibration inputs. Spin mixtures can permit s-wave scattering. Null residual interactions independently or model their phase before unblinding. Vary density and dwell time to expose it.
2. Count each verified three-input launch before mixing. Include misses, lost atoms, singles, unresolved multiples and dumps. Map all port patterns into recorded counts with a confusion matrix measured on separate trials. Do not discard triple losses or identify the absence of light with exclusion. A detector unable to resolve close pairs in the original time-of-flight image needs a new readout, for example adiabatic separation of tagged output submodes before imaging.
3. **Planning example.** Suppose a false triple report occurs with probability $b=10^{-4}$ per launch independent of output, and each true triple member is read independently with efficiency .90. Then the alternative success probability is $b+(1-b)(.9)^3P_{\rm together}=.00852316$. An exact binomial search gives 777 independent launches per tested setting and a threshold of at least two reports against a known binary null. False positive probability .00286, power .99007. These figures assume known calibration and fixed counts. They exclude calibration shots. Even bounding b below $10^{-4}$ with zero false reports at 99% confidence needs **46,050** null trials using $(1-10^{-4})^N\le .01$. Propagate calibration uncertainty jointly and redesign the threshold if b, p, response correlations or U are uncertain.
4. Repeat with physical filtering of the proposed tags. A projection on the common component passes all three with probability .512 in the first control, restoring unit exchange conditional on passing. Tag-blind matched attenuation cannot erase an independent intrinsic defect. An unrestricted new set of unobserved tags can still mimic any residual. Check separated disjoint swaps with four sources, $\chi((12)(34))=p^2$ versus 1.

Only after validating both controls test untagged atoms. If all pair contrasts approach one, this particular three-body gap closes quadratically. A statistically resolved deviation from $t=p^{3/2}$ after independently correcting visibility, phases and selection would challenge the divisible law. No three-port outcome alone proves violation of the exclusion principle for complete modes.
