# A force measurement and a spin measurement of the same source

**Design study.** The mass target failed. No new interaction was measured. The predicted mixed coupling is interesting on projected resonant NMR scales. A dedicated measurement is not justified by demonstrated performance in the records checked.

## What to measure

Translate a 50 µm thick tungsten plate of density 19.3 g/cm³ past a polarized ³He layer with 50 µm uniform effective depth. Use a shielded rotating density pattern for resonant operation. Modulate at the spin precession frequency and read out transverse magnetization with a SQUID. A second, matched, unpolarized force sensor measures the signed anomalous acceleration due to the same pattern. A differential balance with the same areal sampling depth can be scanned in alternate runs. Survey the same physical gaps from the moving mass to the active layer by independent interferometry. Record rotor angle, gap, mass map, force phase, bias field, full spin quadratures and temperature. Calibration with known fields, reference masses and blind injected phase tones precedes all comparisons.

First solve a flat, uniform patch with free-space boundary conditions. This gives a full-on versus absent-source amplitude. The acceleration A is positive towards the mass, after subtracting calibrated Newtonian and other ordinary responses. The frequency Y is the adjacent energy gap divided by h in cycles/s for a quantization axis pointing towards the source. A scan of the spin alone cannot determine both couplings.

For separation z, common thickness D, range λ and lateral angular wavenumber k set
$$
 l=(\lambda^{-2}+k^2)^{-1/2},\qquad
 B(l,z)=\frac{l^2}{D}(1-e^{-D/l})^2e^{-z/l}.
$$
Integrating the static propagator over the transverse plane gives $l e^{-z/l}/2$ in rationalized units. One normal derivative removes l. Integrate over source depth and average over detector depth to get $B/2$. The same depth factor applies to a force and to a spin gradient. At finite k use the density Fourier amplitude and calibrate the lateral averaging separately. All lengths in the next formula are in metres.
$$
 A=C[w B_L+(1-w)B_H],\qquad
 Y=R C(B_L-B_H)/\sqrt5,\qquad
 C=4\pi G\rho\beta^2,\quad w=(1+\varphi^2)^{-1}.
$$
Here $R=(f_p-f_n)g_A M/(4\pi f\beta c)=-1.202317$ Hz per m/s². Two Pauli levels give the factor two, adjacent frequency uses h, and $\hbar/h=1/(2\pi)$. Helium uses the 0478 fractions. G, c, the spin conversion, reduced Planck mass and density are supplied. An independent microscopic normalization agrees within .027% using the rounded Planck input. The model is static over the measurement cycle. It requires $\omega l/c\ll1$, linear unscreened propagation, negligible edge effects or explicit shape correction and fixed spin profiles.

|Gap (µm)|A (m/s²)|Y (pHz)|Equivalent field magnitude (T)|Y/(RA)|
|---:|---:|---:|---:|---:|
|25|7.673 × 10⁻¹²|−10.940|3.373 × 10⁻¹⁹|1.186|
|50|3.526 × 10⁻¹²|−6.120|1.887 × 10⁻¹⁹|1.444|
|75|1.758 × 10⁻¹²|−3.284|1.012 × 10⁻¹⁹|1.553|
|100|9.061 × 10⁻¹³|−1.737|5.357 × 10⁻²⁰|1.595|

[Raw outputs](slab.log) · [Calculation](slab.py). The conversion uses 32.434 MHz/T. A sensor of mass 1 mg would see only $7.67\times10^{-18}$ N at the first station before modulation losses. For a uniform infinite Newtonian sheet the ordinary acceleration is independent of gap. A patterned source loses that simplification.

### Frozen spectral test

Fit one exponential to the first two magnitudes. It predicts 3.424 and 1.915 pHz at 75 and 100 µm. The relative excesses are 4.27% and 10.25%. For $y_j=|Y_j|=a u^j-b v^j>0$ with $a,b>0$ and $0<v<u<1$,
$$
 y_1^2-y_0 y_2=ab(u-v)^2>0 .
$$
Any positive mixture gives the opposite weak inequality by Cauchy–Schwarz. This is a **mixed** response. Negative residues are compatible with positive-semidefinite spectral matrices. The [independent rival](audit.md) preserves both diagonal interactions exactly and the leading mixed residue, while the heavy mixed residue changes sign. At fixed signs a common additive offset drops out of first differences across four gaps. Check sign and baseline before taking absolute values. An offset and an unresolved sign cannot be cured by taking magnitudes.

For Gaussian independent errors and zero bias the first-station amplitude needs a field SE ≤$6.88\times10^{-20}$ T at two-sided size .01 and power .99. For resolved log magnitudes the contrast $2\log y_1-\log y_0-\log y_2=.04180$ needs common log SD ≤.00348, roughly 135 nm if all errors were independent light-pole gap jitter. These are different criteria.

An absolute-error alternative avoids taking noisy logs. For three magnitudes with common SE σ let $q=\Phi^{-1}(1-.01/6)$. Reject the positive family only if all signs are resolved and the smallest possible center value squared exceeds the product of the largest endpoints in the simultaneous $q\sigma$ rectangle. If every error is within $q\sigma$ of the prediction, the worst displacement is $2q\sigma$. The largest admissible displacement is $(y_1^2-y_0y_2)/(2y_1+y_0+y_2)$. This gives sufficient per-gap SE below $3.04\times10^{-22}$ T for 99% power with known baseline, or $1.26\times10^{-22}$ T using the four original observations and differencing with a common offset. Use strict margins, complete blocks and independently bounded biases. The two versions are design comparisons. They are not combined p-values.

## Two tests of the symmetry

**Zero spatial momentum.** Let $L_0=\hbar c/m_0$. The mixed and scalar static Green functions satisfy $G_{as}(0)=G_{ss}(0)$ by the integrated shift identity if the zero-momentum inverse exists. This statement is independent of ss curvature. For k=0 and a sum of massive propagators with no contact terms the integral can be measured in principle by tiling two half-spaces with matching layers. The n-th gap nD occurs n+1 times. With $t=e^{-D/l}$ the first N terms of the geometric sum give
$$
 (1-t)^2\sum_{n=0}^{N-1}(n+1)t^n=1-(N+1)t^N+Nt^{N+1}.
$$
Thus $\sum(n+1)Y(nD)=R\sum(n+1)A(nD)$ in the infinite limit. Each stripped spectral term contributes $l^2/D$. This probes the zero-momentum identity only when the separated spectral integral exhausts the static propagator. At δ=1 both normalized sums are proportional to $L_0^2/D$. Eight terms give ratio .999898. Starting 25 µm away changes the infinite ratio to 1.35253. **A physical shield precludes the naive zero-gap test.** Unobserved short-range channels could also bias a continuation. Do not extrapolate using the law being tested.

**Finite-gap replacement, exploratory.** In the local canonical quadratic model the first field equation implies for the measured responses throughout an empty scan
$$
 A(z)=(1+k^2 L_0^2)y(z)-L_0^2 y''(z),\qquad y=Y/R .
$$
This follows by differentiating the a equation along the normal. Rigid convolution commutes with this derivative. The identity survives an arbitrary change to the source-side ss response so long as the a equation and spin readout remain unchanged. Higher derivative or kinetic mixing terms can violate it even when the zero-momentum identity holds.

Take $x=(z-z_1)/(z_2-z_1)$ from 0 to 1 over 25–100 µm, $W=30x^2(1-x)^2$. Both W and its first derivative vanish at the boundaries. Integrating twice by parts gives a comparison of recorded values without numerical differentiation,
$$
 \int_0^1 W A\,dx =
 \int_0^1\left[(1+k^2 L_0^2)W-\frac{L_0^2}{(z_2-z_1)^2}W''(x)\right]y\,dx .
$$

[Quadrature and Z3](window.py) · [Output](window.log). For anchors δ=.25,1,4 the numerical mismatch is below $10^{-12}$. At δ=1 the same-sign rival misses by −13.55%, kinetic mixing +.10 by +4.85%. For a 1 mm density period the rival misses by −14.20%. Composite Simpson integration with 17 equally spaced points gives .0146% relative discretization error at k=0. Doubling the intervals reduces that to .00093%. These are numerical calculations on smooth model signals. They do not bound unmeasured structure between real stations.

With the k=0 predicted integral $2.70\times10^{-12}$ m/s², two independent equal error allocations, and the same Gaussian size and power, the rival separation calls for roughly $1.68\times10^{-13}$ m/s² and $2.16\times10^{-21}$ T per station. These numbers use the 17-point weight norms .3150 and .9041. A real matched test requires the full covariance, including relative gain, gap and material uncertainty. A spatially arbitrary source-synchronous background can pass this scalar integral. Vary the integration window and the modulation wavelength in held-out runs. The exact finite-window relation tests an equation of motion, not the microscopic origin of that equation.

## Is the experiment feasible?

[ARIADNE's precursor](https://arxiv.org/abs/1403.1290) exploits resonant nuclear spin response. [Measured rotor study](https://doi.org/10.1103/PhysRevResearch.4.013090) estimates 4–5 pT/√Hz near 55 Hz in a short test and a modeled coherent component below 10 pT at the sample. Its proposed $10^9$ shielding would reduce 10 pT to $10^{-20}$ T. This is a design comparison, not a demonstrated integrated experiment. See [PSI and stellar checks](stellar.md).

For a 50% sinusoidal density amplitude at a 1 mm period our illustrative field amplitude is $4.64\times10^{-20}$ T at 75 µm and $6.43\times10^{-21}$ T at 150 µm, before lateral and resonance transfer. At 75 µm the projected $10^{-20}$ T scale is within B's factor 100. Under the convention $\sigma=B_{\rm noise}/\sqrt{\tau}$ for a calibrated amplitude, a million seconds there needs ≤$9.47\times10^{-18}$ T/√Hz for the absolute planning test. Coherent leakage does not average away. Gaps include walls and shielding. The 25 µm gap and 50 µm active depth are aggressive design assumptions. The real rotor, thickness, spatial averaging, demodulation convention and relaxation must be recalculated before transferring any forecast.

**First laboratory step** is a blinded background and transfer measurement with a nonmagnetic dummy pattern. Alternate dense and mass-compensated patterns behind identical conducting faces. Swap sides and reverse the bias field with signed spin readout. Map rotor magnetic multipoles, calorimetry, electrostatic patches, shield motion, normal forces and gradients. Change the grating pitch and reverse rotation. Inject known magnetic harmonics, compare spin response with a matched magnetic reference, and check pressure, diffusion and coherence. Register the full uncertainty model before scoring. A mass-correlated magnetic field plus an electrostatic force can reproduce two independent readings. Infer no novel force if the joint nuisance model still admits this rival. The demonstrated PSI scale fails the run gate and no complete instrument meeting these requirements was established.

### Decision and power addendum after [#1017](https://github.com/prabhatg/no-time-physics/pull/1017)

The original gate fixes two-sided size 1%, desired power 99% and the factor-100 demonstrated-reach rule. There is no new raw-data hypothesis test. The mass comparison is algebraic. The stellar and laboratory screens use the published limits under the named scenarios. Their frequentist size and power for a two-state alternative are not recoverable from the reported limits alone. Treat the historical cooling rejection as conditional. The matched power estimates below are late design calculations, without retrospective preregistration.

For a fixed signed amplitude observed with zero bias and Gaussian error, reject the null at absolute standardized value above 2.575829. At true standardized amplitude d the power is Φ(d−2.575829)+Φ(−d−2.575829). If the projected field scale were a one-standard-error sensitivity of 10⁻²⁰ T, the illustrative 50% grating would give powers near 1, .98050, .43418 and .02725 at 25, 75, 100 and 150 µm. The designated 99% target is missed at 75 µm. These are individual design points, without scanning for the best observation. For a hypothetical matched linear Gaussian torsion measurement the two normalized template lengths from the Lee screen allow d between their absolute difference and sum, for all correlations. Power at 1% size is only 1.306% to 1.332%. This exercise does not recover the original experiment's detection rule. See the last rows of [slab.log](slab.log).
