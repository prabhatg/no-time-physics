# A laboratory challenge for a new spin interaction

**Decision.** Do not build this apparatus to see the fixed theory. Its predicted signal failed the size gate. The following is a generic test and an instrument qualification plan. The larger test amplitude is an artificial injection, disfavored for a freely emitted solar particle. No new gas measurements or calibrated three-channel noise records are available here.

## One surviving coordinate

Use a spherical receiver of radius 1 cm with co-located polarized ³He, ¹²⁹Xe and ¹³¹Xe. Resolve simultaneous signed phase slopes during free precession, with optical pumping interrupted or decoupled. Define positive frequency by adjacent energy increasing with spin projection, in cycles/s. Reverse a separate spherical ³He source of radius 2 cm, equivalent to $10^{21}$ fully polarized nuclei. Keep the detector fixed during a reversal. At each spacing r and orientation j form the source-odd half-difference vector y. Write
$$
 y=\gamma B+\mathbf1\,\Omega+aX+d,\quad
 w=\frac{\mathbf1\times\gamma}{|\mathbf1\times\gamma|},\qquad
 w\cdot y=(w\cdot a)X+w\cdot d .
$$
The common sign on the tabulated gyros can be absorbed in B. Use signed slopes (−32.434,−11.777,+3.491) MHz/T for planning. A co-rotating frame shifts all three frequencies equally in ideal signed units. Verify that with an independent turntable and gyroscope. Calibrate actual in-cell slopes and their uncertainties in blinded training blocks. Lock them before testing. If the rotation vector differs, replace the universal vector by its calibrated value and requalify.

Here $w=(.345714,-.813452,.467737)$. The stretched spin fractions $a_i=f_{p,i}-f_{n,i}$ give an adjacent-level coupling $2a_i$, since the Pauli sum acts as $2a_i\mathbf J_i$ in a fixed multiplet. On the source leg count $2J_i$ times vector polarization per atom. The last [0476 shell map](../LAW-0476/spin-audit.md) with frozen helium gives $a=(-.900,-.638,+.175)$ and $w\cdot a=.289693$. All five maps keep the sign, with amplitudes from .174844 to .595856. These are alternate nuclear models. A shift on Xe-129 alone equal to $(w\cdot a)X/w_{129}$ fakes the entire contrast. The other two components of the difference can be absorbed in B and Ω. Three species do not separately identify proton and neutron couplings.

## Which additional measurements would matter?

1. **Spatial trace.** Choose the spin axis parallel to the line of centers and then along each of two orthogonal transverse directions. Rotate both source axis and analysis axis, keeping the centers fixed. Sum the three projected half-differences, $S=L+T_1+T_2$. In each setting acquire both signs separately. Simultaneous reversal of both physical spins leaves a bilinear energy unchanged. In homogeneous free space the trace of an ordinary point dipole tensor vanishes away from the source. For the proposed pseudoscalar potential use $+\alpha K\sigma_{1i}\sigma_{2j}\partial_i\partial_j(e^{-\kappa r}/r)$ with isovector signs on the two legs, $K=(\hbar c)^3/(4m_N^2)$ in eV m³ with mass in eV. [The source audit](source.md) gives the sign reference and finite-volume derivation. For uniform disjoint spheres write $F(z)=3(z\cosh z-\sinh z)/z^3$ and $x=\kappa r$. Then in Hz
$$
 (L,T_1,T_2,S)=\frac{2N_sK a_s(w\cdot a)}{h}\frac{\alpha F(\kappa R_s)F(\kappa R_d)e^{-x}}{r^3}
 (x^2+2x+2,-1-x,-1-x,x^2).
$$
A massless pole drops out of S. It could still contribute to L and T. The trace requires the same transfer across orientations. A shield with different responses can spoil it.

2. **Blind third station.** For equally spaced centers 10, 15 and 20 cm, define $A_i=-r_i S_i$. A single positive amplitude requires $(A_0,A_1,A_2)=A(1,t,t^2)$ with $t=e^{-\kappa\Delta r}$. Use the first two only to predict the third. For two poles with positive near contributions A and B the residual $A_0A_2-A_1^2=AB(s-t)^2$. General positive mixtures give a weighted variance. Signed mixtures can evade it. Report incompatibility or lack of resolution separately.
3. **Force and energy.** For prepared spin projections $n_d w_i$ in units of ℏ, or the equivalent signed combination of calibrated separate runs, the interaction energy trace is $h n_d S$. Hold populations fixed when differentiating. The radial force on the detector, positive outwards, is $\mathcal F=-hn_d\partial_r S=hn_d(\kappa+1/r)S$. Exchange source and detector roles, rescale by their measured spin populations and verify equal and opposite loads. Mount the cells on independent force sensors with reference loads for coils, shields and supports. Measure torque, angular impulse and translational work, monitor pump, thermal and return-current records, and include field momentum in transients. Do not assign pump recoil to mutual force. The ratio $\mathcal F/[h n_d(\kappa+1/r)S]$ tests the action conversion across isotopes only when resolved. h in J s is supplied. A classical reciprocal energy can also pass.
4. **Source substitutions, exploratory.** At equal $2JNP$ with matched spherical profiles, replace the helium source by each Xe isotope. A single pole gives an outer product of source and detector charges. On the last map the relative traces must be $(1,.70889,-.19444)$ against $(1,.75632,-.20805)$ for neutron only. Test the sign change in Xe-131 with independently measured ordinary moments. This alone is weak evidence. For example form source weights $v\propto\gamma\times f_n$ to cancel both the magnetic moment and a neutron-only response. [decision.log](decision.log) gives $v\cdot a=.001298$ on the calibration map. Switching nuclear maps gives neutron leakage up to .0672. In the source plane perpendicular to γ the sine of the angle between the two charge hypotheses is only .00433 on that map. A dipole-compensated source can throw away almost all ability to tell the two theories apart.
5. **Four-shell test, exploratory.** A [constructive magnetic rival](shell.md) matches arbitrary finite line readings and derivatives with displaced spin profiles and unrestricted multipoles. It costs large fields between stations. Hold orientation fixed and translate a rigid receiver on four concentric shells around an empty point, all inside the same homogeneous field region. For example use R=2.5 cm and center 30 cm from the source, with independent mapping out to b=20 cm. This changes the geometry and signal size. Let $A_n$ now denote the angular mean at radius nR and $V_n$ the second difference of $nA_n$, taking the zeroth product as zero. Every harmonic component cancels even for different rigid species profiles. For a screened field $A_n=H+S_0\sinh(n\kappa R)/(n\kappa R)$. Require resolved $V_1$, fit the range from $V_2/(2V_1)=\cosh(\kappa R)$ and predict $V_1(V_3+V_1)=V_2^2$ on the fourth shell. Require the same range as in the line scan. See [proof and finite sampling bound](shell.md). The fourth shell is a prediction only if geometry and angular quadrature are locked first. Nonrigid profiles, magnetic boundaries, finite-frequency currents and source-linked environmental changes remain distinct competing explanations.

## Test amplitudes and controls

Last map, artificial $\lambda=10$ cm, $\alpha=10^{-10}$, $n_d=10^{18}$. T denotes **one** transverse arm. [Reproduce](model.log).

|Centers|L (nHz)|T (nHz)|S (nHz)|Force trace (N)|
|---|---:|---:|---:|---:|
|10 cm|−.0507174|+.0202870|−.0101435|−1.344 × 10⁻²⁵|
|15 cm|−.0132161|+.0045573|−.0041016|−4.530 × 10⁻²⁶|
|20 cm|−.0046645|+.0013993|−.0018658|−1.854 × 10⁻²⁶|

The 10 cm source field before compensation is about 2.15 nT. Even spending the entire .03 nHz bias allowance on one axial Xe-129 channel demands fractional mismatch below $1.46\times10^{-9}$ on this field. Recompute after independently mapped compensation. A 250 nHz source-synchronous Xe-131 estimator shift would leak 117 nHz. A differential rotation at $2.58\times10^{-6}$ of the full terrestrial rotation scale consumes the same budget. Common rotation is removed. Barnett magnetization and orientation-dependent contact shifts require their own calibration.

[Independent gas audit](lab-audit.md) includes He/Xe resolution, two-Xe sensitivities, 2026 work on alkali polarization and Xe magnetization, quadrupole systematics and contact measurements. It normalizes $w_{129}=1$ and uses a slightly different helium matrix element. [Independent source calculation](source.md) uses a larger source and a helium-only detector. Neither forecast is the table above. Prior high-field gas spectra do not establish a simultaneous nHz covariance matrix.

**First run should be a veto test.** Perform blinded randomized ABBA and BAAB resets, with matched heating shams, unpolarized gas, source off, a calibrated compensation winding and leakage amplified deliberately. Interleave two magnitudes and both signs of holding field, receiver polarization changes, gradient reversals, rotation dithers, wall orientation and alkali density changes. Record the entire Xe-131 triplet, all signed phases with independent cycle-slip checks, source vector magnetometry, motion, field maps, temperature, diffusion, pressure and pump currents. Test a second shield layout. Measure the full frequency-dependent covariance, map each nuisance response and propagate calibration errors through the sum. Inject a synthetic signed three-channel phase pattern downstream to test recovery separately from the coil null. Keep calibration runs separate. Reject interpretation if any unconstrained response spans the contrast, if raw records are missing or if the independently bounded combined bias exceeds budget. The available evidence fails qualification now.

## Operating characteristics

[Calculation](decision.py) · [results](decision.log). Assume 64 independent complete reset blocks per station, .8 nHz trace scatter per block, .1 nHz standard error and .03 nHz bounded bias at each station. No such performance is established. A two-sided near threshold .2876 nHz bounds the false alarm probability by .009996 for Gaussian noise. The worst-case power is .00403 at the illustration since bias can exactly cancel it. A sufficient true magnitude for 99% power is .550235 nHz, requiring $\alpha=5.425\times10^{-9}$ at 10 cm range on the last map. The conditional solar cap gives only .0000288 nHz. No allowed high-power window under these assumptions.

For $Y_i=-S_i$ use simultaneous 99% Bonferroni intervals of radius .323520 nHz, including bias. Multiply by $r_i$ to give $[L_i,U_i]$. Declare unresolved unless every lower endpoint is positive. For resolved data intersect $(0,1]$ with every interval
$$
 [(L_j/U_i)^{1/(j-i)},(U_j/L_i)^{1/(j-i)}],\qquad i<j .
$$
This is exact feasibility since the scaled amplitude intervals must intersect pairwise on a line. Report the frozen third-station prediction independently. The confidence rectangle is a joint consistency test, not an extra fitted range. Finite positive κ excludes the exact t=1 endpoint. Retaining it makes the test conservative.

Exploratory zero-bias simulations use 100,000 paired draws per row with NumPy seed 478. The single range is 10 cm. The mixture has equal near amplitudes at 5 and 20 cm ranges. Counts include all trials. Monte Carlo standard errors of proportions are at most .00159. No population prior or discovery odds are assigned.

|Near magnitude (nHz)|Single resolved|Single rejected|Mixture resolved|Mixture rejected|
|---:|---:|---:|---:|---:|
|.0101435|0|0|0|0|
|1|6,518|0|6,110|0|
|10|100,000|0|100,000|28|
|50|100,000|0|100,000|99,845|
|100|100,000|0|100,000|100,000|

A resolved signal can still have almost no discriminatory power. Positive replication, calibrated cross-talk bounds, spatial tests, a feasible independent force measurement and competing interactions would all need review before interpreting an anomaly.
