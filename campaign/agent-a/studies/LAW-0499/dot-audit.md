# LAW-0499 · A fixed Bell projection in a biexciton cascade

**Assessment under [the gate](gate.md).** There is no usable primary modulus comparison here. Five integrated Bell fidelities test how one quadrature varies with splitting. Under a fixed phase convention, the fair model overpredicts the endpoint. Changing the phase of the first exit removes most of the discrepancy. The data leave that convention and possible changes in contrast unresolved.

## Measurement

[Huber et al., Phys. Rev. Lett. 121, 033902 (2018)](https://doi.org/10.1103/PhysRevLett.121.033902), [preprint](https://arxiv.org/pdf/1801.06655), pp. 2–5, QD1 only. An exciton between biexciton and exciton photon emissions has splitting $S$ and measured lifetime $\tau=241(10)$ ps. Use $x=S\tau/\hbar$ with $\hbar=658.212$ μeV ps. Near cancellation the paper reports $S=0.1(2)$ μeV, tomographic fidelity 0.960(2), concurrence 0.922(5) and six-correlation fidelity 0.959(7). Use the last as the approximate zero point for the same observable as Fig. 3b. The other two measurements share data. Eq. 4 estimates the dot-light fraction $k=0.978(4)$ from autocorrelations. Spin time 11(8) ns or 14(10) ns and optical phase −9(4) degrees come from fits to this scan. They cannot serve as independent calibrations.

The authors report no temporal postselection. Bragg gratings distinguish the two spectral lines and optical retarders compensate rotations. Normalized independent delay jitter integrates out over the whole decay. A finite coincidence gate, polarization-dependent efficiency, or spectral response can change that conclusion. For acceptance $w(t)$ the timed overlap is $\int_0^\infty w(t)e^{(-1+ix)t/\tau}dt / \int_0^\infty w(t)e^{-t/\tau}dt$. The discrete version weights each record by its acceptance. No gate or jitter correction was inferred from the plot. Splitting fluctuations and the resolution limit also matter near zero.

For an ideal balanced HH/VV subspace with normalized off-diagonal coherence $C$, concurrence is $|C|$ and the phase-optimized fidelity is $(1+|C|)/2$. With white admixture of weight $1-p$, concurrence becomes $\max(0,p|C|-(1-p)/2)$. The plotted Eq. 2 estimate uses fixed linear, diagonal and circular correlations. Under this simple noise model it probes

$$
f=\frac{1+p+2p\,\mathrm{Re}(e^{i\delta}C)}4.
$$

This assumes a common set of analysis axes and normalized Bell projection. An uncalibrated rotation or unbalanced detection could invalidate that identification. A low measured real part alone cannot upper-bound the modulus.

## Numerical comparison

[dotcheck.py](dotcheck.py) includes all pixel centers, approximate bars, axes and experimental inputs. [dotcheck.log](dotcheck.log) records the calculations. The black points in Fig. 3b were read on the 1224 by 1584 pixel page 5, cropping at (100,360) and enlarging fivefold. Major ticks at x = 338 and 1213 span 0–6 μeV, y = 207 and 868 span 1–0.5. Vertical half bars are about 0.011, horizontal half bars 0.21–0.37 μeV. A one-original-pixel shift changes splitting by 0.034 μeV or fidelity by 0.0038. The first row uses the published value for calibration. No point from the corrected inset was added.

With $\delta=0$, take constant $p=(4 f_0-1)/3=0.9453$, including preparation losses. The pole comparison uses $C=(1-s)/(1-se^{i\theta})$ with $\theta=-x\log s$ or the timed integral $C=1/(1-ix)$. These are secondary descriptive comparisons.

| S in μeV | x | Observed f | Fair | Continuum | Fair with shifted initial phase |
|---:|---:|---:|---:|---:|---:|
|≈0|0|0.959|0.959|0.959|0.959|
|0.487|0.178|0.942|0.949|0.944|0.946|
|1.433|0.525|0.862|0.885|0.857|0.867|
|2.640|0.967|0.762|0.795|0.731|0.753|
|4.896|1.793|0.635|0.700|0.599|0.635|

Unweighted rms residuals on the four nonzero points are 0.0383 fair, 0.0243 continuum, 0.0135 for an illustrative $s=0.9$, 0.1959 for constant calibrated fidelity and 0.3340 for zero coherence at the same $p$. At the endpoint the fair and continuum moduli are 0.519 and 0.487, while their real parts are 0.452 and 0.237. This explains the sensitivity to phase. The graph does not supply full marginal uncertainties and covariance, or an independently fixed analysis phase and efficiency model. No likelihood ratio or family rejection is assigned.

* **Origin.** Multiplying fair $C$ by $e^{i b\theta}$ with $b=0.3253$ determined solely from the last point yields the last column. This extra splitting-dependent phase requires a physical phase element or fractional propagation. It cannot be produced merely by counting an extra whole return. A full return instead gives 0.441 at the endpoint.
* **Optics.** Keeping the low calibration sets $p=(4f_0-1)/(1+2\cos\delta)$. Requiring $p\le k$ allows offsets up to 18.2 degrees in magnitude. At the positive limit the fair endpoint falls to 0.666. Varying $k$ by 0.004 moves that value by about 0.002. A continuum sensitivity check at −9 degrees gives 0.632 under this simple rotation. A setting-specific transverse contrast factor of 0.698 would also reconcile the fair endpoint at zero phase. Its presence has not been established.
* **Spin.** As an alternative to static loss, suppose a spin reset completely randomizes polarization. Match the surviving fraction $g=p/k$ at zero splitting. For timed exponential spin survival use $x\to gx$ as in Eq. 3. For independent spin survival $r$ per completed return, $g=(1-s)/(1-sr)$ and the normalized coherence uses survival $sr$ at the original phase step. Fair and continuum then give 0.710 and 0.604 at the endpoint. The mapping is an assumption about loss.
* **Calibration.** Changing one input at a time by the horizontal endpoint bar, 10 ps in lifetime or 0.007 in low fidelity changes the nominal fair endpoint by about 0.0055, 0.0053 or 0.0044. A residual 0.25 μeV at the low point adds 0.0018 at zero offset. These are sensitivities, with no automatic independence assumption.

## Exploratory bound and a cleaner measurement

There is a fixed-channel test even if phase calibration is unavailable. For any affine Bell probability $f(C)=B+\mathrm{Re}(zC)$ nonnegative on the unit disk, $B\ge|z|$. The geometric circle satisfies $|(1+s)C-1|=s$. Writing $(1+s)C=1+s e^{i\gamma}$ gives

$$
f(C)=\frac{f(1)+s f(e^{i\gamma})}{1+s}\ge\frac{f(1)}{1+s}.
$$

This absorbs a common apparatus phase into $z$. It requires a true zero-step calibration, a fixed channel and no splitting-dependent starting phase, postselection normalization or loss. Fair gives 0.6393, or 0.6412 if fixed white background enforces $f(e^{i\gamma})\ge(1-k)/4$. The endpoint lies within one approximate vertical bar of both thresholds. This post-extraction observation is exploratory.

A prospective single comparison would measure both coherence quadratures and populations at $x=\pi/\log 2=4.532$ (12.38 μeV here), normalizing against a low-splitting reference with independently bounded differential losses. The continuum predicts 0.2155 versus the calibrated fair minimum 1/3. A Gaussian normalized-modulus estimate with total standard error 0.025 and negligible bias gives 0.993 power at two-sided 0.025 against that fixed minimum. This is a design calculation. It needs stable axes, background and spin controls, integrated acceptance, a separate lifetime calibration and bias checks on modulus estimation. The observed experiments still allow timed dynamics with the same phase and records.

The script verifies the complex geometric sum at 512 and 1024 terms and the timed integral through 40 lifetimes by Simpson quadrature on 4096 and 8192 intervals. Errors against closed forms stay below $10^{-8}$.
