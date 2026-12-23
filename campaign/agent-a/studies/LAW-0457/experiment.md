# Measurements and proposed laboratory decisions

## Rejecting the literal particle assignment

The [post-review specification](addendum.md) makes a deliberately minimal transfer. Use the proton mass 938.27209 MeV to set the unit, a unit diagonal isovector axial current, a spherical charge distribution in the scalar frame and no boosts, meson cloud, recoil correction to radii or exchange currents. In the thin wall $G=-F$ so the spatial spin density has an even part proportional to $\hat r(\hat r\cdot\mathbf s)$. Angular integration gives $g_A=1/3$. With spin along x and momentum transfer along z, the transverse normalized second moment uses $\langle n_x^2 n_z^2\rangle/\langle n_x^2\rangle=1/5$. Thus $r_A^2=3R^2/5$. These static estimates require an extra identification with relativistic form factors. A charged weak transition between different pseudoscalar partners also requires current matching. The following test applies only to the stated diagonal transfer.

[Calculations](matter.py) · [Scores](matter.log). ln BF compares the fixed prediction to the normalized Gaussian likelihood averaged over a uniform [0,2] in the listed units for charge and radius, [0,1] fm² for squared axial radius. Equal prior odds. Treat each input separately.

|Quantity|Thin wall|Reference|ln BF|
|---|---:|---:|---:|
|Axial charge magnitude|0.3333|[1.2754 ± 0.0013](https://pdg.lbl.gov/2023/listings/rpp2023-list-n.pdf#page=11)|−262564|
|Proton rms radius|0.37178 fm|[0.84075 ± 0.00064 fm](https://physics.nist.gov/cgi-bin/cuu/Value?rp)|−268469|
|Axial radius squared|0.08293 fm²|[Deuterium 0.46 ± 0.22 fm²](https://arxiv.org/abs/1603.03048)|−0.848|
|Same squared radius|0.08293 fm²|[2026 chiral analysis of lattice data 0.312 ± 0.037 fm²](https://arxiv.org/abs/2606.30834)|−16.79|

**Reject the rigid single-carrier proton.** Large log penalties describe fixed numbers evaluated with measurement errors only. They are not calibrated significances for a strongly coupled expansion. The deuterium data alone have limited precision. Equating the charge radius instead requires $PR=3.737$, losing equal gaps, and gives $r_A^2=0.4241$ fm². It leaves the axial charge problem. The structure tests distinguish particle models. The same structure with only k switched off has identical structure likelihood.

For an electron the thin rigid prediction $g/2=5/6$ misses [1.00115965218059(13)](https://doi.org/10.1103/PhysRevLett.130.071801). Restoring $\hbar c$, $|d/e|=\hbar/(12Mc)=3.218\times10^{-12}$ cm. The [HfF⁺ result](https://arxiv.org/abs/2212.11841) is $(−1.3\pm2.0\pm0.6)10^{-30}$ e cm with a 90% bound $4.1\times10^{-30}$ e cm under the electron-only interpretation. Our result exceeds that bound by $7.85\times10^{17}$. Even the favorable sign has log likelihood ratio about $-1.19\times10^{36}$ against zero under Gaussian extrapolation. A free multiplier uniform on [−2,2] has evidence about $4.94\times10^{-19}$ relative to zero. This excludes the unscreened rigid interpretation. A neutral carrier has no such prediction.

## Spin measurements inherited from 0456

Replayed the [original experiment and source conventions](../LAW-0456/experiment.md) using [the current script](bench.py) and [full output](bench.log). The scalar pin transfers $k_p=1/3$, $k_n=-1/3$ only if the nucleons have opposite tags and this support. Ordinary matter has no known such pin. Set electron response to zero for this test. The old Rb ratio cancels the leading electron contribution. For a fixed signal A, a Gaussian summary $y\pm s$ gives $\ln[L(t)/L(0)]=ytA/s^2-(tA/s)^2/2$. Average both signs for a folded magnitude and integrate t uniformly over [−2,2] for a flexible comparison. Equal model odds.

|Input|Fixed / zero|Flexible / zero|
|---|---:|---:|
|[Xe-129 and Xe-131](https://arxiv.org/abs/2303.10352), Schmidt, 3.1 ± 65.4 nHz magnitude|0.998596|0.998130|
|Xe, last of [five spin projections](https://arxiv.org/abs/1407.2671)|0.999970|0.999960|
|[Hg](https://doi.org/10.1103/PhysRevLett.68.135) Schmidt, 9.1 × 10⁻²¹ eV neutron recast as zero ± limit/1.96|0.999995|0.999994|
|[Rb](https://arxiv.org/abs/1707.00745), ratio times 10⁹ of 5.8 ± 1.7 ± 6.6|1.000008|1.000000|
|Illustrative product, last Xe and alternate Hg maps plus Rb|0.999978|0.999960|
|[Neutron EDM](https://doi.org/10.1103/PhysRevLett.124.081803), aligned spectator angle and neutral carrier|1|1|
|[MICROSCOPE](https://arxiv.org/abs/2209.15487), common free fall and unpolarized samples|1|1|
|Inverse square, no new macroscopic pole|1|1|

The Hg proxy and rounded Rb calibration do not replace an apparatus likelihood. The first and second rows are alternatives. No present spin evidence. An artificial one-unit charged dipole at the neutron mass would exceed the $1.8\times10^{-26}$ e cm bound by $9.72\times10^{10}$. There is no justified conversion from the neutral model to that trial. A residual anomalous unit at Earth's depth still gives the [0456 static EDM penalty](../LAW-0456/experiment.md). MICROSCOPE's $(-1.5\pm2.3\pm1.5)10^{-15}$ gives a ratio of 0.767 for a trial $+10^{-15}$ violation. At $R/\delta=10$ the scalar range is $\delta/2=0.0186$ fm at the proton scale. A [52 μm force test](https://doi.org/10.1103/PhysRevLett.124.101101) has no useful sensitivity. Nuclear matching is missing and cannot be scored as a pass. The old [0455](../LAW-0455/gravity.md) kilometer-scale pole remains excluded if restored.

## Laboratory program, ranked by feasibility

1. **Reanalyze existing reversals**, if accessible, before procurement. Allow $5k–15k for signs, blind injections and independent timing audits. The electron and proton tests already reject those direct identifications. Subsequent tests ask independent questions.
2. **Condensate winding**, about $10k–30k incremental on an existing ring apparatus. Build on [persistent flow](https://arxiv.org/abs/0709.0012). Prepare two internal components in azimuthal modes +n and −n for n=0,1,2. Reverse both and swap populations. Measure winding by interference, spin-resolved populations by imaging, angular momentum independently by calibrated angular Doppler spectroscopy or torque on a weak rotating barrier including recoil. Predict $L_z/\hbar=n(N_+-N_-)$ for single-mode occupations. Use imbalances ±0.4 and a balanced null. Compare with a state with 10% of all atoms in the positive component transferred from +1 to −1, preserving populations and majority phase winding. Its shift per total particle is −0.2. Require a midpoint 0.1, 64 blocks, SD ≤0.10 and bias ≤0.01. A phase slip, missing atoms or torque to the trap must enter the budget. This tests the single-harmonic condition. It cannot establish an axial weight.
3. **Wall analogue**, budget $20k–60k assuming programmable coherent couplers and phase readout. Implement the [radial matrix](chain.py) in a coupled-mode network. At 16 cells per radius there are 384 amplitudes out to 6R. Use both derivative orientations, then 32 cells per radius if feasible. Calibrate local mass, couplings, the first two energies and signed P spectroscopically at zero drive. Apply a gradient by changing each matrix element by $-g\{Z,H\}/2$ in operator notation. Apply an independent compensating onsite operator $+g h Z$ with h equal to zero, the measured level E or the model total M. The normalized slope changes by $1-h/E$. In the ideal equal-gap limit the three slopes are $1/3,0,-1/12$. Use actual finite-chain calibration to test the ratios. These programmed forces simulate different holders. A real dynamical wall would have to supply M independently.

   Extract eigenfrequency slopes from a weak coherent sweep at both signs of $gR=10^{-5}$ and half that value. Normalize energies to $\hbar$ times the calibrated angular frequency unit. For a 1 MHz cyclic unit a coefficient of 1/3 shifts a peak by about 3.33 Hz at the larger gradient. Compare both tags, interleave randomized zero settings, and measure the empty network. Challenge a local point dipole tuned to the same linear slope with $Z\propto z(r^2/R^2-1)$. The 16-cell sharp case at $m_\infty R=4$ predicts **0.03711** for the shaped drive. The center gradient of this drive is −1. A center-gradient rival fitted to the linear case therefore predicts **−0.32655**. A zero-width shell reading only the drive at R predicts zero. Use the closer zero rival for sizing. Test a pure cubic or second radial width to challenge a two-coefficient rival. A free response to every profile is unidentifiable.

   Require 64 valid blocks per contrast. Test separation ≥0.035 with SD ≤0.02 and bias ≤0.002 for the shaped slope, and separation 1/12 with SD ≤0.04 and bias ≤0.004 for thin-limit support. The nearer midpoint error for a Gaussian mean is $\Phi[-(D/2-b)\sqrt{64}/s]$, below $3\times10^{-10}$ in both cases. For nonideal support use the measured finite-size prediction and reprice if the separation falls below 1/12. Finite bandwidth, gain imbalance and drift can preclude the needed precision. A classical network tests the operator identities only.
4. **Physical spin test**, conditional on an interaction equivalent to scalar pinning. Use [liquid xenon and proton-rich pentane](https://arxiv.org/abs/1201.4438) and a separate [gas Xe/He rig](https://arxiv.org/abs/1708.05772). Use the 0456 field-reversal protocol, signed frequency ratios, Earth rotation subtraction, horizontal controls, hidden sign injections, independent cell and gradient reversals. Predictions in nHz for the last nuclear map follow.

|Hypothesis|Xe-129 / proton|Xe-129 / helium-3|
|---|---:|---:|
|Scalar relative weight a=0 or total energy support|0|0|
|Scalar a=1 with measured axial transfer|−1.200|−1.033|
|Scalar a=2, old H19|−2.400|−2.066|
|Dirac equal gaps, scalar pin|−1.254|−1.080|
|Dirac, carrier support|+0.314|+0.270|

With $d_i=\nu_{\rm Xe}-r_i\nu_i$ after half-differencing reversals, $r_H=-11.777/42.577$, $r_{\rm He}=11.777/32.434$, the rows of B are $10.41238(X-r_i f_i)$ nHz with $X=(f_p,f_n)_{\rm Xe}$, $f_H=(1,0)$, $f_{\rm He}=(-0.03,0.87)$. Both signs of the microscopic shift can yield the same detector polarity. The one-cell pilot tests zero only. Across the five maps the minimum liquid amplitude is 0.9489 nHz. Target mean SD 0.10 nHz, bias ≤0.05, reject zero at absolute reading above 0.30759 nHz.

For fresh two-channel data use the [0456 sign-intersection test](../LAW-0456/experiment.md). The old 0.03 nHz error gives a conservative power bound of only 0.302. Require 0.015 nHz SD and bias ≤0.0075 nHz per mean. Use 256 independent blocks per channel at SD ≤0.24 nHz. With $R_i$ a row of $B^{-1}$, require both signed estimates to exceed $0.0075\|R_i\|_1+2.57583(0.015)\|R_i\|_2$ on all five maps. False sign classification ≤0.01 including the reversed direction. The union bound over maps and both stages gives **power ≥0.99437**, including a 0.002 loss allowance per stage, for the declared scalar-pin alternative against zero or a wrong sign. This does not discriminate all nonzero alternatives or arbitrary nuclear maps.

With independent Gaussian errors the last-map Fisher matrix $B^TB/0.015^2$ has pp, pn, nn entries 42851, 99134 and 265018. If the scalar rule alone is imposed, $(k_p,k_n)=a(1,-1)g_A/4$, conditional information for a is 11143. Jointly freeing two couplings and a leaves rank at most two. One cannot infer the boundary weight separately. Distinguishing the nearby a=1 case needs independent structure and support information.

Allow 80 attempts per 64 accepted blocks, blind drop criteria, and a failure probability ≤0.002 per stage or per analogue campaign. Count silent channels, failed preparations, unreturned work and lost coherence. Withhold classification if independent bias, covariance, calibration or loss tests fail. For the spin rig halve the previous tilt and field budgets to approximately 0.15 microradian and $1.91\times10^{-19}$ T of reversal-correlated mismatch. Budget a $40k feasibility pilot and up to $700k more for 640 block-days plus systematic checks on existing rigs. All costs are estimates excluding new facility capital. None of the precision or loss budgets has been demonstrated in this geometry.
