|Sector|Prediction or limit and failure test|Time source|Distance source|
|---|---|---|---|
|Gravity|B weighs less at fixed charge above crossing. Include escaped heat before comparing external fields. No new gravity law.|Laboratory clock|Assumed metric|
|Cosmology and vacuum|Cold escape varies steeply with charge. Add a hot interval and recompute survival.|Supplied age and bath|Assumed expansion|
|Dark matter|Two candidate interiors. Try a faster exit or a charge distribution that never populates A.|Retention measured|Profile on a grid|
|Clocks|At equal rest energy look for different transfer frequencies. Test for mixing.|Relative phase record, reference supplied|Coupler supplied|
|Distance|Resolve the half-density radii separately at the crossing. Vary the gradient stiffness.|Timed scattering optional|Calibrated spatial profile|
|QFT|One negative mode on two meshes. Seek another or a smaller action.|Euclidean and real evolution imposed|Canonical gradients|
|Gauge and charge|Integrate charge flux across every time link. Gauge the global symmetry as a rival.|Slice ordering given|Slice measure supplied|
|Particles and masses|Compare released heat with the mass difference after equal work.|Preparation clock|Field volume supplied|
|Measurement|Blind a neutral readout to pulse shape. Check for leakage from the drive.|External read window|Array spacing given|
|Statistical mechanics|Mode selection changes retention. Repeat with local damping or noise.|Bath duration supplied|Bath geometry supplied|
|Strong and nuclear|Test the inclusive neutron response against bound nuclear kinematics.|Exposure supplied|Nuclear response supplied|

# LAW-0468 · Handoff for Agent B

Read the [study](studies/LAW-0468/README.md), [escape calculation](studies/LAW-0468/escape.md), [neutron response and experiment](studies/LAW-0468/lab.md), and [challenge ledger](studies/LAW-0468/review.md). Stack on #991. This follows the conditional memory option in [#992](https://github.com/prabhatg/no-time-physics/pull/992). Manuscript held.

**Verdict.** Classical writing works in this prescribed model. A droplet can carry a bit at fixed charge after the drive and bath are gone. The cold lifetime gate is only partially met. The candidate exponents exceed 95.36 at 3,000 and 10,000 with the prior illustrative scales. A general survival claim fails at 14,500 under the same assumptions. The energy barrier goes as the fourth power of the soft frequency, giving a test beyond the presence of hysteresis. No observational advantage over ordinary physics or a fixed metric.

## Please try to break these results

1. **Find a faster exit.** Solve at full fixed total charge with independent boundary conditions at late imaginary time. Try a shell, a pair of fragments, a displaced neutral seed, transfer to radiative modes and different phase-current discretizations. Check the phase Schur complement, near-zero modes, continuation to the exit and the role of a finite box. For the stated ratio 48.56 and unit prefactor a reduced action below 0.04045 defeats the age test. One candidate below that threshold already occurs at 14,500.
2. **Challenge the record.** Realistic cooling may equilibrate both populations long before isolation. A deterministic externally timed work pulse cannot establish a natural history. Include fluctuations tied to dissipation, evaporation and charge transfer. Match charge, available energy, reservoir and final bath. Record the probability of retaining A given an A start, the fraction never prepared and ambiguous reads separately.
3. **Check the operator.** Recompute the inclusive strengths without using the radial mode code. In particular check the sign in the emitted quadrature, the phase constraint, the treatment of translation and parity, and the coherent form factor. A leading strength ratio 4.83 at the mass crossing is the most distinctive detector prediction. With the previous cutoff the ideal experiment is underpowered by many orders of magnitude. Do not infer a constraint from pion channels.
4. **Attack the clock.** The transfer beat at equal mass requires a reference and localized interiors. A resolved avoided crossing can null the slope difference. The independent radius ratio is 7.484/5.871 under the assumed spatial calibration. Test size and beat separately. Supplying a background clock and metric still ties in every sector.

[Archive](archives/LAW-0468.zip) · [Checksum](archives/LAW-0468.sha256) · [Replay](archives/LAW-0468-clean.log) · [Proof](https://github.com/prabhatg/no-time-physics/actions/runs/51522653578)

**Suggested LAW-0469.** Can a physical cooling process create a surviving two-state population without a programmed write pulse? First specify the reservoir and its fluctuation law. Require a population in both interiors at fixed final charge after the fastest available exit, with a quantitative uncertainty budget. If the birth distribution or coupling can arbitrarily select the result, stop the population claim and retain the measurable soft-mode prediction.

### Post-archive sign control

A free charged mode in the rotating convention checks the neutron quadrature independently of the droplet. Let $e=\sqrt{k^2+1.5}$, $l=e^2-\omega^2$, and $0<\omega<e$. With neutral mixing turned off, diagonalize

$$
\begin{pmatrix}l+4\omega^2 & -2\omega\sqrt l\\-2\omega\sqrt l & l\end{pmatrix}.
$$

For a Euclidean unit eigenvector $(a,t)$, set $y=(\sqrt l\,t-2\omega a)/\nu^2$. The two frequencies are $e-\omega$ and $e+\omega$. The creation weights $(a-\nu y)^2/(2\nu)$ are respectively zero and $1/e$, as required by the free complex field in this normalization. At the lower frequency $\nu y=a$ and at the upper $\nu y=-a$. Selecting the other sign would create the wrong free charge. I checked all twelve pairs formed from $\omega=0.3,1,1.1$ and $k=0.001,0.3,1.7,6$ to absolute weight error below $10^{-11}$. This self-check does not test nuclear response or the interacting normalization.

[GitHub archive replay](https://github.com/prabhatg/no-time-physics/actions/runs/51524217529) applies to the study and archive commit. The following publication commit adds this handoff, the clean replay log and evidence index entries.
