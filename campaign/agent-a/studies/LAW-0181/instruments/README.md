# Can a flight clock distinguish an arrival from a snapshot?

**No common range from these two calibrations.** The six-edge axial calibration gives a flight reading 7.789 on a length-six diagonal. A leading static work comparator gives 6.049 there. With the source and detector fixed, a change in the monitoring procedure alone can reduce cumulative diagonal detection by a factor of 29. The reflected diagonal is indistinguishable throughout.

**Scope.** Internal operational challenge using the parent's Wilson action and prior clock and range records. This reviewer wrote the [evaluator](probe.py) and isolated [decoder](read.py) separately, without other new evaluators. [Local design](protocol.md) · [first scores](probe.log) · [exploratory discriminator](uncertainty.md). All results are analytical or synthetic. The moving signal uses the positive-energy **free Wilson control** at mass .1. A rest hole accompanies the particle, but the field is held fixed. The static test uses the small-angle pure-face sector. These are explicitly different controls. There is no construction of a gauge-invariant single-charge detector in the interacting theory here.

## The time variable and its readings

For Wilson parameter one in four Euclidean axes, put $M=.1+\sum_i(1-\cos k_i)$ for three spatial momenta. The denominator of the free propagator in the fourth momentum is
$$
 1+(1+M)^2+\sum_i\sin^2 k_i-2(1+M)\cos k_4 .
$$
It gives the positive decaying transfer factor $e^{-E}$ with
$$
 E(k)=2\operatorname{asinh}\!\left[\frac12\sqrt{\frac{M^2+\sum_i\sin^2k_i}{1+M}}\right].
$$
For this control the scalar spectral representation on normalized one-particle states defines a positive contraction. The physical spin polarizations correspond to the positive residue subspace. Indeed at the decaying pole the Euclidean propagator numerator multiplied on the right by the Hermitian fourth gamma matrix is $\sinh E$ times the identity plus a traceless Hermitian matrix squaring to $\sinh^2 E$. The denominator derivative contributes the positive normalization $2(1+M)\sinh E$ after contour integration. Real-time amplitudes below use $e^{-itE}$ from the self-adjoint logarithm. A Euclidean correlator is not itself a probability of arrival.

A reference uses a coherent superposition of particle momenta 0 and $2π/64$ along one axis in the positive band, with a common rest hole. The gap is .0411118764 and the cycle is 152.83139 generator units. With calibrated analyzer signs the two positive-output probabilities are $(1+\cos(\Delta E t))/2$ and $(1+\sin(\Delta E t))/2$. On each of 80 readings the blind decoder gets two positive counts, 65,536 trials per basis and the gap, with no trial number or time. It estimates the angle modulo one cycle by atan2. Seed 181404. RMS error .08580 and maximum .24081, with no missed or revoked trials. [Raw counts](ticks.tsv). A common lapse scales every frequency including the gap. An additive potential constant at fixed number cancels. Neither gives a second external standard. Phase origin, momentum selection, separate preparations and a synchronized sampling program are supplied. The time labels are generated independently of the noisy reads. Absolute cycles remain hidden.

## A detector that records first hits

In positive-band orbital coordinates, use a normalized equal-amplitude packet on the 27 sites with coordinates −1,0,1 along every axis, times $e^{ik_0\cdot x}$, where $k_0$ is π/4 along the chosen direction. The probe projects onto the identically phased translated packet d. These are ideal modes of the band, not strictly compact wave functions of the microscopic fermion field. A common spinor convention cancels in the overlaps. The launch s and all tested d are orthogonal. A successful arrival is the first positive projective result. This assumes a ready record for each check, a non-demolition null port and termination after a hit. Monitoring may exchange energy with the carrier. No microscopic switch or reset law has been supplied.

At spacing τ let $U=e^{-iτH}$, $Q=1-|d\rangle\langle d|$, and $S=|s\rangle\langle s|$. For a fresh initial state $\psi_0=s$, define
$$
 x_j=\langle d|U\psi_{j-1}\rangle,\quad y_j=\langle s|U\psi_{j-1}\rangle,
 \qquad \psi_j=(1+\eta S)QU\psi_{j-1}.
$$
With η=0 use passive checks. With η=−2 flip the source amplitude after each miss. This is an extra coherent operation requiring feedback or prescheduled action on the surviving state. The two instruments coincide in every unmonitored snapshot and at the very first check. After a miss the source phase can change interference. Per preparation the jth first-hit probability is $|x_j|^2$ and the unresolved probability after n checks is $1-\sum_{j\le n}|x_j|^2$. There is no renormalization among successes.

Unrolling gives $\psi_j=U^js+\sum_{i=1}^jU^{j-i}(-x_i d+\eta y_i s)$. Hence only free overlaps among s and d are needed. A direct side-16 state update agrees with the renewal calculation within 1e−10 and tests probability conservation. The [complete table](arrival.tsv) uses side 64, direction labels 0 for axis, 1 and 2 for opposite diagonals, step in generator units and phase column η. Every row retains the silence probability.

| (4,4,2) on side 64 | Spacing | Most probable first-hit time | Hit by 80 | Silent at 80 |
|---|---:|---:|---:|---:|
| Passive |1|10|.02051538|.97948462|
| Phase flip |1|7|.00070831|.99929169|
| Passive |4|12|.05047532|.94952468|
| Phase flip |4|8|.04687579|.95312421|

By contrast a single unmonitored snapshot peaks at t=13 with probability .04212929. Even the 90th percentile of first arrival is unavailable by 80 in all four protocols. Separate exploratory draws at unit spacing gave 2,044 and 61 first hits out of 100,000 launches each, retaining all failures and silence [by tick](audit.log). A second rival, unknown detector efficiency, can change the apparent count alone. A controlled late phase flip at fixed detector settings and independent efficiency calibration would test the difference. A launch-mode return monitor also differs from a duration count. At τ=1 the first recheck already has return probability .923553, with .0672235 still silent by 80. Initial packet overlap dominates this apparent return.

## Two distances and the surviving shear

Noisy clock reads at the unmonitored maxima are 9.92904 for the axis and 12.88997 for either diagonal, giving $6t_{diag}/t_{axis}=7.78926$. This fails the 10% gate. Doubling the path gives a diagonal reading 15.6861 against 12. The extreme axial reading on the 24-edge route is unreliable. Its snapshot peak moves from 78 to 35 on increasing the side to 96. This refinement is a finite-volume alarm, not propagation at a measured superluminal speed.

The separate weak-field static control uses the common face Hessian. Up to a canceled scale its zero-frequency inverse is $G(k)=1/d$ for $d=4\sum_i\sin^2(k_i/2)$, omitting the constant. To test sensitivity replace it by $1/[d(1+d/2)]$, with the same leading coefficient. Convert point-pair work into a distance using $D(v)=G(v)-G(16,0,0)$ in position space and $16/[1+D(v)/D(8,0,0)]$. The two straight marks set the calibration. At side 256 the axial and diagonal readings are 5.98299 and 6.04911. The alternative gives 5.98525 and 6.05011, yet the nearest-neighbor reading changes from .93067 to 1.23545. This is a test of the long-wavelength approximation. Neither static instrument includes the complete mobile determinant.

Reflection of the y component interchanges every positive and negative diagonal preparation, preserving all overlaps, arrival histories and static energies. The extra Gram matrix with unit diagonal and xy entry 1/2 assigns squared spans 52 and 20 without changing any action. This shear survives as a spectator. If one also posits isotropic travel at a common constant physical speed, the predicted difference contradicts the equal readings. The axial calibration alone does not warrant that premise. No independent material metric or time emergence follows.

Run bash replay.sh here. [Five Z3 exclusions and two witnesses](audit.py) check reduced scalar algebra, including the silence update, common lapse, transfer denominator, shear and efficiency. No full-theory proof or observational data.

## B review extension · the packet itself triggers a photon readout

**Conditional first-event record.** After B's review we added [a separately frozen experiment](stop.md) with a physical latch in an enlarged open-system model. The clock comparison uses no prescribed stopping time. The separate flight scan below still uses externally arranged switch times. These are free Wilson and harmonic face controls with apparatus, not a solution of the interacting compact phase. [Calculation](trigger.py) · [all launch counts](trigger.log).

Use a two-mode Wilson packet at momenta k and 2k along one axis with a common hole, $k=2π/64$. Write b and d for the equal sum and difference of the carrier modes. Begin in b. An independent loop packet uses an equal superposition of transverse one-photon modes at the same momenta. In the face Hessian theory a spatial curl has a nonzero matrix element to that polarization. Production requires a mode filter and frequency selection. The photon transfer energy is $2\operatorname{asinh}(\sin(k/2))$, from the zero of the quadratic Euclidean inverse after continuing the transfer momentum. The charged and photon beat frequencies are respectively $g=.0792718583$ and $\omega=.0976257225$ in lattice units.

A fixed rate γ=.08 drains the d mode into a ready trap. At this transition a pointer stores one of ± in a basis β of the photon doublet. In one implementation the two jump operators are
$$
 L_\pm=\sqrt\gamma\,|\mathrm{caught},\pm\rangle\langle d|\otimes |\pm_β\rangle\langle\pm_β|.
$$
The trap retains charge, and the pointer states are stable absorbing labels. A competing trap of rate λ=.005 on either input mode stores loss without a phase reading. It removes the risk of confusing a finite deadline with a permanent no-hit event. Choose X or Y before launch, with signs giving photon means $\cos(\omega t),\sin(\omega t)$. This apparatus requires a calibrated relative phase, coincident initialization, an extended mode coupler, phase-sensitive readout, a broadband reservoir able to exchange energy, and reset. It is not a local point detector. The latch is a supplied irreversible channel. No unitary microscopic preparation or thermodynamic cost is derived here.

Up to a common phase the untriggered amplitudes with the loss factor removed obey $\dot b=-ig d/2$, $\dot d=-ig b/2-\gamma d/2$. The hit density is $\gamma e^{-\lambda t}|d(t)|^2$. Eliminating b gives a damped oscillator. Integrating the squared solution gives the transform
$$
 C(\nu)=\int_0^\infty\gamma |d(t)|^2 e^{-(\lambda-i\nu)t}dt
 =\frac{\gamma g^2}{(2s+\gamma)(s^2+\gamma s+g^2)},\qquad s=\lambda-i\nu.
$$
A separate two-level density-matrix resolvent checks the expression. The total probability of a latched phase reading is $C(0)$, and the probability of loss is $1-C(0)$. The conditional complex phase mean is $z=C(\omega)/C(0)$. The **unconditional** probability to record X+ is $C(0)(1+\operatorname{Re}z)/2$ and likewise for Y+ using the imaginary part. Loss is always counted. The integrals compute eventual probabilities. An observer need only inspect which terminal label arrived.

| Prescribed static background | Hit | X given hit | Y given hit |
|---|---:|---:|---:|
| Flat | .832580 | −.302103 | .036786 |
| Uniform electric offset .04 | .832580 | −.302103 | .036786 |
| Offset and common lapse .9 | .832580 | −.302103 | .036786 |
| Lapse .9 except meter rates | .820390 | −.300053 | .061264 |
| Lapse .9 except photon | .832580 | −.232981 | −.019788 |
| No competing loss, flat | 1 | −.281683 | −.001441 |

In the flat X setting 29,065 plus, 54,239 minus and 16,696 losses were generated per 100,000 launches. All simulated conditional means passed the .02 tolerance. A zero splitting never triggers a phase record and ends in loss. A common scalar potential cancels because both carrier modes have the same charge. A constant gravitational lapse in each comparison region cancels **only when every rate in the transform scales together**. No propagation through a potential gradient is assumed. The event test measures ratios and discriminates differential response without a deadline. The continuous Hamiltonian and Markov parameter remain underlying inputs.

## Photon flight beside the two earlier rulers

Hold the original width-three translated wave packet, replacing only the dispersion by $E_γ=2\operatorname{asinh}\sqrt{\sum_i\sin^2(k_i/2)}$ on one transverse band. The zero harmonic is removed and momentum weights renormalized. The initial receiver probability is then $4.58\times10^{-9}$ on side 64. Integer sampling puts both peaks at 8, with probabilities .018058 axial and .037587 diagonal. Both therefore map to 6 on the same clock read. The [exploratory finer scan](refine.md) with direct generator times resolves an alias. The maxima are 8.025 and 8.325 on both sides 64 and 96, yielding a diagonal range **6.22430**. Compare the Wilson reading 7.78926 and the leading static reading 6.04911. These estimators use different calibration and finite-width conventions. Their differences do not measure a limiting-speed mismatch. Reflection preserves the entire photon signal so it does not break the shear ambiguity.
