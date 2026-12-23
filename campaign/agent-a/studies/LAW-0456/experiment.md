# Spin signs and laboratory tests

## Which hypothesis is actually testable?

[B's prompt](https://github.com/prabhatg/no-time-physics/pull/966#issuecomment-8012374568) proposes quark masses with phases $t_i\theta$, $t_{u,c,t}=+1$, $t_{d,s,b}=-1$ and $\theta=\ln N$. Use the same signs for Dirac neutrinos and charged leptons respectively. Choose the static, supported terrestrial congruence and constant mass moduli for this test. A stationary reference, ordinary metric calibration and zero additional axial counterterm are assumptions. Free fall need not give the same local gradient. The complete [charge-weighted lump](lump.md) and pure [gauge vortex](flux.md) both give zero in the stated limits. The **imposed lock** is their physical rival.

Removing the mass phase by a chiral change of variables gives $t_i\partial_\mu\theta J_{5,i}^\mu/2$ plus anomaly terms. The gravitational Hamiltonian is $H=k\hbar\boldsymbol\sigma\cdot{\bf g}/c$, $\mathbf g=-c^2\nabla\ln N$, with $k_e=-1/2$. The operator is P and T odd. A scalar lapse needs an odd coupling beyond P- and T-even gravity. The color anomaly cancels in the traceless direction. A constant non-singlet phase can be absorbed by chiral vacuum alignment. At low spatial momentum a neutral pion can follow a traceless mass phase. For a quadratic chiral energy proportional to $(\nabla\pi)^2+m_\pi^2(\pi-\theta)^2$, the minimizing response is $m_\pi^2/(q^2+m_\pi^2)$. This tends to one at terrestrial wavelengths. In a rotated basis it is the longitudinal axial response including the pion pole. Do not add the two descriptions. See [Dashen](https://doi.org/10.1103/PhysRevD.3.1879), [nucleon axial structure](https://arxiv.org/abs/1911.13150) and [weak chiral matching](https://arxiv.org/abs/2102.13112).

With isospin symmetry and a common strange and heavy correction $s=-\Delta s+\Delta c-\Delta b+\Delta t$,
$$
k_p=(\Delta u-\Delta d+s)/2,\qquad
k_n=(-\Delta u+\Delta d+s)/2 .
$$
This simple matrix-element mapping neglects isospin breaking, electroweak operator mixing and threshold corrections. A physical matching must run the current coefficients and matrix elements consistently. The sign persists for $|s|<\Delta u-\Delta d$. At $g=9.80665$ m/s² the signed gap is $2k\hbar g/c$ or $10.41238 k$ nHz.

|Input|Proton k|Neutron k|Interpretation|
|---|---:|---:|---|
|Locked $g_A=1.2754$|+0.6377|−0.6377|[Neutron decay normalization](https://pdg.lbl.gov/2024/listings/rpp2024-list-n.pdf), isovector only|
|[Park et al.](https://arxiv.org/abs/2503.07100)|+0.6380|−0.5830|u 0.781(25), d −0.440(39), s −0.055(9) at 2 GeV, heavy moments omitted|
|[Four-flavor lattice estimate](https://arxiv.org/pdf/2502.05274#page=5)|+0.6445|−0.6045|u 0.832(28), d −0.417(22), s −0.037(18), c 0.003(13), b and t omitted|

The nominal single-nucleon gap is $2.7461\times10^{-23}$ eV or 6.640 nHz. These are three benchmark transfers, not independent detections. The common axion in the flux model has a color anomaly and instead needs [singlet matching](https://arxiv.org/pdf/1511.02867#page=19). Its gradient is not assumed here.

## Reanalysis with the prior studies' conventions

[Code](bench.py) · [Numerical output](bench.log) · [0454 source conventions](../LAW-0454/experiment.md) · [0455 EDM and tower checks](../LAW-0455/experiment.md). In each experiment compute $R(t)=L(t)/L(0)$ at $t=1$ and average over a flexible multiplier uniform on $[-2,2]$ at equal prior odds. For a Gaussian summary $y\pm s$ and signal $tA$, $\ln R=ytA/s^2-(tA/s)^2/2$. For a magnitude average the two sign likelihoods. Upper-limit proxies set the center to zero and SD to the quoted limit divided by 1.96 for a sensitivity illustration only.

|Channel|Fixed / zero|Flexible / zero|Conclusion|
|---|---:|---:|---|
|Xe Schmidt|0.994871|0.993185|Indistinguishable|
|Xe last shell row|0.999890|0.999853|Much weaker sensitivity after cancellation|
|Hg Schmidt proxy|0.999983|0.999977|No resolved effect|
|Hg alternate projection proxy|0.99999986|0.99999981|Projection-dependent|
|Rb rounded calibration|1.000015|1.000000|No resolved effect|
|Static and annual neutron EDM, exactly traceless, same residual angle|1|1|No induced angle shift|
|Ti–Pt universal leading response|1|1|Same as metric fall|
|19.9 km force absent|1|1|No prediction of this particular pole|
|Gravity Probe B with the same tensor action|1|1|No relative change|

The illustrative joint result for the last Xe and Hg projections with Rb is 0.999905 for the imposed law versus zero and 0.999853 for a free multiplier. It uses independent Gaussian apparatus summaries and an Hg proxy. The individual tests are more informative than this approximate product. There is **no evidence for the proposed sign reversal**.

### Species mapping matters

* [Zhang et al.](https://arxiv.org/pdf/2303.10352) used **xenon-129 and xenon-131**. There is no Xe–He gravity result in that paper. Use $|A|/(2\pi)=3.1\pm65.4$ nHz and signed $\rho=-3.37337$. For each nucleus $K_i=f_p^i k_p+f_n^i k_n$. Rescale the contrast $K_{129}-\rho K_{131}$ by the original Schmidt denominator 0.325326. The [five spin maps](https://arxiv.org/pdf/1407.2671#page=6) give signed estimates from −6.640 to −0.973 nHz. The published neutron gap limit $5.3\times10^{-22}$ eV is about 19.3 times the nominal free gap.
* [Mercury](https://doi.org/10.1103/PhysRevLett.68.135) constrains a nuclear combination. Use the $9.1\times10^{-21}$ eV neutron recast from Zhang Table II as a proxy and normalize $K_{201}+0.369139 K_{199}$ to the Schmidt value per unit neutron. The alternate fractions are a phenomenological check, not a precision Hg shell calculation.
* [Rb](https://arxiv.org/pdf/1707.00745) uses proton coefficients −5/42 and +1/4 with electron coefficients 1/6 and 1/4. The leading electron term cancels in the ratio. Use $\Delta R=(5.8\pm1.7\pm6.6)10^{-9}$ and the rounded pair $15\times10^{-9}$ and $3.4\times10^{-18}$ eV for the slope. Do not interpret the nuclear response as a pure total-spin coupling. The nominal proton gap is about 124,000 times below that energy ceiling.
* For He, Xe, Hg and Rb we use the available microscopic, Schmidt and alternative fractions in [Kimball](https://arxiv.org/pdf/1407.2671), Tables IV and VI and Eq. 48, and the Rb experiment's hyperfine mapping. We did not establish equally reliable many-body shell coefficients for all isotopes, especially Hg and Rb. This is a limitation on precision and motivates the selected pairs.

|Species or hyperfine state|Nominal effective k|Model|
|---|---:|---|
|Proton|+0.638|Hydrogen nucleus|
|³He|−0.574|n 0.87, p −0.03|
|¹²⁹Xe|−0.407|n 0.658, p 0.020|
|¹³¹Xe|+0.112|n −0.181, p −0.006|
|¹⁹⁹Hg|+0.213|Schmidt neutron −1/3|
|²⁰¹Hg|−0.213|Schmidt neutron +1/3|
|⁸⁵Rb, upper hyperfine|−0.159|Including electron|
|⁸⁷Rb, upper hyperfine|+0.0344|Including electron|

**Other nulls.** The [static neutron EDM](https://arxiv.org/abs/2001.11966) cannot distinguish two theories with the same aligned angle. A residual one-unit trace referenced to Earth instead gives $1.6704\times10^{-25}$ e cm with central conversion, likelihood ratio $3.38\times10^{-49}$ against zero. One effective anomaly unit at annual frequency gives $3.96\times10^{-26}$ e cm, proxy ratios 0.521 and 0.537 using [the smoothed annual curve](https://arxiv.org/pdf/1708.06367#page=4). A constant offset cannot cancel a time-varying trace. The old at-most $10^{-10}$ angle budget allows at most 0.144 residual trace units at Earth if nothing else uses it.

[MICROSCOPE](https://arxiv.org/abs/2209.15487) gives $(-1.5\pm2.3\pm1.5)10^{-15}$, a $+10^{-15}$ trial has ratio 0.767. Equal elementary phases do not guarantee identical composite mass response. The [19.9 km geophysical exclusion](https://arxiv.org/pdf/hep-ph/0405231#page=2) still applies if the old unit-strength scalar is retained. In 0455 the ideal half-space proxy gave log ratio −149691. H19 has no compulsory scalar of that strength or range. Eliminating the color anomaly does not eliminate all radial matter forces. [GP-B](https://pubmed.ncbi.nlm.nih.gov/21702590/) gives $-37.2\pm7.2$ versus $-39.2$ mas/yr for GR. Unity versus *no frame dragging* gives $6.02\times10^5$ and a uniform coefficient on $[-2,2]$ gives $7.21\times10^4$ versus no dragging. A classical gyro tests the tensor source. The intrinsic-spin alternatives tie.

## A two-stage sign experiment

Use two independently calibrated apparatuses, each with two co-located species. The first combines proton-rich pentane with hyperpolarized liquid xenon, as in [liquid-state comagnetometry](https://arxiv.org/abs/1201.4438). The second uses [Xe–He gas precession](https://arxiv.org/abs/1708.05772). These are precedents for paired readout. The performance targets below have not been demonstrated in this gravitational reversal geometry.

**Selection.** For signed precession rates take $d=\nu_i-r\nu_j$, $r=\gamma_i/\gamma_j$. Use the half-difference after field reversal and subtract the Earth rotation contribution with coefficient $1-r$. Calibrate sign with known injected phase slopes. Among the five candidates below, maximize the minimum absolute contrast over the nuclear cases divided by $\sqrt{1+r^2}$ for equal independent raw noise. Actual species noise and run time can change the ranking.

|Pair|Worst normalized contrast, nHz|Last-shell signed signal, nHz|
|---|---:|---:|
|¹²⁹Xe / proton|1.750|−2.400|
|¹²⁹Xe / ³He|1.393|−2.066|
|³He / proton|0.730|−0.918|
|¹²⁹Xe / ¹³¹Xe|0.090|−0.316|
|¹³¹Xe / proton|0.003|+0.618|

A proton and a neutron have opposite nominal shifts, but **signed magnetic subtraction can cancel them**. The two selected *differential* readings are both negative. A single result cannot establish both signs.

1. **Pilot.** In the liquid apparatus use randomized complete ABBA and BAAB sequences with the field up and down relative to gravity. Record phase, local gravity, gyro orientation, temperature, polarization, gradients and field magnitude. Insert horizontal controls and reverse spin preparation separately. The lowest predicted magnitude across the fifteen tested transfers is 1.504 nHz. The first exploratory SD of 0.30 nHz gave only 95.96% net power. At 0.24 nHz the pilot reaches 99.585% but the conservative two-stage bound is only 98.97%. Require independently established SD ≤0.22 nHz for the run mean and absolute bias ≤0.10 nHz. Threshold $|\bar d|>0.666683$ nHz gives size ≤0.01 and net power ≥0.99759 with Gaussian errors and a 0.002 failed-campaign allowance. A null can exclude the specified amplitude if $|\bar d|+0.666683<1.5035$ nHz. This is a test against zero only.
2. **Resolve two signs with fresh data.** Combine the mean liquid and gas contrasts in that order. For the design use $r_H=-11.777/42.577$ and $r_{\rm He}=11.777/32.434$, then measure shielded ratios in situ by field dithers. Define $X=(f_p^{129},f_n^{129})$, $H=(1,0)$ and $Y=(-0.03,0.87)$. The response matrix has rows $10.41238(X-r_H H)$ and $10.41238(X-r_{\rm He}Y)$ in nHz, acting on $(k_p,k_n)$. All five projections are invertible. Their minimum absolute determinant is 6.393 nHz². For the last shell model $\hat k_p=0.40492d_1-0.77883d_2$, $\hat k_n=-0.03657d_1+0.35107d_2$. The old common half-slope gives $(4.970,1.942)$ nHz. Neither raw polarity alone suffices.
3. **Decision.** Plan 64 fresh independent blocks per channel, SD ≤0.24 nHz per block and absolute bias ≤0.015 nHz per mean. With independent channels and $R=B^{-1}$ for each projection matrix $B$, require both $\hat k_p>c_p$ and $-\hat k_n>c_n$ for **every** projection. Use $c_i=0.015\|R_i\|_1+2.57583(0.03)\|R_i\|_2$. For the last map the cuts are 0.08559 and 0.03309. If the true map belongs to the tested set, a false sign claim must pass an incorrect one-sided test on that map. The size is at most 0.005 for the predeclared direction, or 0.01 for allowing the reversed pair too. Fisher information $B^TB/0.03^2$ has entries $(10713,24784,66255)$ in pp, pn, nn order conditional on known calibration. The code checks five generative and five analysis maps across all three benchmark coupling vectors. A union bound on ten missed inequalities and a 0.002 failed-campaign budget gives **minimum projected power 0.99388**. If advancement requires a positive pilot, the union bound across both stages gives at least 0.99148 power under the same operating assumptions (separate failure allowances). These are exploratory design revisions before any experimental runs. The guarantee does not cover arbitrary mixtures of untested nuclear coefficients, unknown correlated systematics or independent probe-specific axial operators.
4. **Stop conditions.** Allocate 0.0045 nHz each to rotation and field sampling, 0.003 to density and chemical shifts, and 0.003 to other leakage and analysis. The first corresponds to about 0.30 microradian worst-case angular control against 11605.761 nHz Earth rotation. The second corresponds to $3.82\times10^{-19}$ T of reversal-correlated mismatch. Dither gradients and temperature, exchange cells, fit polarization decay, use magnetic shielding, independently measure orientation and interleave hidden zero and signed signals. Xenon in two media can have different systematic shifts. An arbitrary species-dependent vertical shift can imitate the target. Require independent bounds. Include failed fills, silent sensors, drift and missing reversals. Allow at most 80 attempts per 64 valid blocks with blinded rejection criteria. Withhold classification if the invalidity rate, covariance or bias budgets cannot be validated.

**Incremental planning costs in USD.** First reprocess archived reversals if available ($5k–15k). A liquid pilot on existing equipment could allocate $15k for cell and gas preparation and $25k for field and tilt controls. Only after passing the pilot, allow two rigs at up to 80 block-days each at $1k per day plus $60k independent systematic checks, about $220k additional. Salaries, facility capital and new cryogenics are excluded. These are planning assumptions. No present instrument was verified to reach the target or established as globally cheapest.

## Independent analogues

* **Wall test.** In a tunable two-component wave medium that realizes the specified Hamiltonian, calibrate the dilute threshold, coexistence density and wave spectrum. Measure wall work per area at coexistence, extrapolating curvature and drive rate to zero. Relative to the predicted baseline the nonlinear rival gives 1.18079. Midpoint 1.09040 with 36 independent blocks of SD ≤0.10 and bias ≤0.01 gives Gaussian error below $10^{-6}$ before invalidity. The requirement to synthesize and verify the potential is substantial.
* **Pinned double vortex.** Calibrate flux, penetration length, spectra and single-vortex work in a two-component superconducting or programmable field analogue. Measure reversible work to merge equal flux quanta per unit length. Compare 0 to −0.032725 in units of single-vortex tension. Use 64 independent cycles with SD ≤0.02, bias ≤0.002 and midpoint −0.01636. Conditional one-sided error is below $5\times10^{-9}$. Extrapolate pinning force, demagnetization, finite thickness and hysteresis. Loss, uncontrolled core splitting or work not recovered on reversal invalidate the estimate. Allow $10k–40k for an existing-platform feasibility study of either analogue. These test nonlinear field energy, not a gravitational or strong-CP signal.
