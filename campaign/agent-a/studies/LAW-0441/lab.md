# Laboratory proposal · Blind directional response and memory tests

[Executable design](lab.py) · [Filter coefficients, ratios and errors](lab.log) · [Port covariance](tensor.log)

**Question.** Can a directional exchange with equal low-frequency shear gains transfer a single complex calibration to a second frequency? This is a controlled analogue. The astronomical test in [observations.md](observations.md) tests the physical claim about gravity.

## A. First choice, a two-channel electronic analogue

Use a simultaneous multichannel digitizer, synchronized waveform source and two identical programmable filter banks or analog RC networks. Budget as an estimate $300–1,000 in incremental components with existing instrumentation and three to five engineering days. Each nonzero filter arm implements $\tau_j\dot x_j=e-x_j$ and contributes $g_j(e-x_j)$ to the stress in parallel with unit elastic response. Use $\tau_j=h_{\rm lab}/r_j$. The 16-arm rates and strengths are in the log. Nonnegative least squares compresses the theoretical response over 30 frequencies and the high-frequency modulus. Maximum absolute error on the three specified probes is below $7.1\times10^{-6}$ for the nominal coefficients. Recheck measured tolerances and anti-alias transfer before opening labels. The approximation used the full theory curve. A programmed filter confirming its own coefficients provides an instrumentation check only.

1. Prepare three randomized, blinded units using the return spectrum, a single relaxation and a two-relaxation rival. The calibration observer may read only zero drive, DC and $\Omega=\omega h_{\rm lab}=0.01$. Set $h_{\rm lab}=1$ ms. Calibrate common gain and electronics delay by direct loopback. Use sinusoidal lock-in and signed quadratures. Settle at least ten slowest populated time constants or independently bound the remaining transient. Log temperature, power and empty runs. Reverse leads and drive sign, exchange the two banks, use a sham resistor and repeat at half amplitude to check linearity.
2. The single relaxation fits *both* quadratures with $r=0.01037447,\ g=0.17302291$. Two positive arms at rates 0.002 and 0.05 also fit. No further adjustment. Read the dimensionless excess modulus, real part and loss $-\mathrm{Im}\,M$, at the two concealed frequencies.

|Drive|Approximate Hz|Return real / loss|One pole|Two poles|
|---|---:|---:|---:|---:|
|Calibration|1.592|0.08333 / 0.08645|Same|Same|
|First test|6.366|0.17048 / 0.17779|0.16212 / 0.04205|0.21888 / 0.18796|
|Second test|25.465|0.36923 / 0.35644|0.17230 / 0.01117|0.41591 / 0.10851|

3. **Primary cut.** For the single-pole null use mean loss above 0.10992 at the first test. With 16 independent complete blocks, individual Gaussian SD at most 0.08 and systematic error bounded by 0.01, worst tail is 0.00191 per side. The two-pole rival passes this test. Require loss above 0.232 at the second test to distinguish it as well. Its smaller margin after bias exceeds 0.113, or 5.6 standard errors. Under either rival the chance of accepting the proposed spectrum is below 1%. Under the proposed spectrum the union bound gives conditional power above 99.8%. Require at least 99.5% joint completion probability under each law for unconditional power above 99%. Validate these assumptions in a separate pilot. A failed preparation, dropout, clipped reading or revoked calibration makes the scheduled campaign unresolved. No optional extensions. Count errors and unresolved attempts over **all** campaigns.
4. A finite bank with more rates can interpolate a finite dataset. A reversible oscillator continuum matches the entire causal response. The test selects between specified transfer functions only. A thermal noise test would need absolute gain, bath temperature, bandwidth and pump dissipation. Do not claim a measurement of fundamental erasure.

## B. Can the same hardware see two helicities?

Use nine signed sensor channels corresponding to the three axes and six square diagonals. Subtract the reference counts, form the symmetric second moment and read three normalized outputs proportional to $S_{xx}-S_{yy},2S_{xy},S_{xx}+S_{yy}$. Rotate the drive with a physical goniometer or independently calibrated mixers at 0°, 22.5°, 45° and 90°. A linear shear rotates its two outputs twice as fast. Excite an equal-axis pulse separately to check common-mode rejection. Record raw ports before any trace subtraction. Subtracting the trace digitally cannot demonstrate dynamical suppression.

With random fixed-total batches the variance ratio trace to plus is 1/3 and the plus to cross ratio is one for the tuned weights. Axis-only inputs have a silent cross response. Equal port weights predict 1.5 for plus to cross. A further exploratory discriminator gives each port an even spatial transfer $\cos(k\cdot\Delta x)$. For a z wave of phase $\beta$ across an axial edge, the xy diagonals carry cross and have zero z displacement. The plus channel splits equally between the plane and out-of-plane diagonals. Predicted gains are $(1+\cos\beta)/2$ and one. At $\beta=\pi/3$ look for 0.75 and 1 after zero-phase calibration. This probes microscopic anisotropy under that extra transport assumption.

## C. Six-node control from LAW-0440

Reproduce the [prior six-port network](../LAW-0440/lab.md) on the same bench using the original bridge. Measure all outlets under equal in-phase and antiphase drives at 3 and 5. Test a unit drain at 0 and then a second at 3. The open 3D comparison requires two independent monopole radiators in a calibrated free field or a separate emulator. A six-node assembly alone cannot realize an infinite exterior. Use $kr=10\omega$ for the reference.

|Loss ratio at dimensionless angular frequency|0.02|0.04|Octave slope|
|---|---:|---:|---:|
|One outlet|1.60 × 10⁻⁷|2.57 × 10⁻⁶|4.003|
|Open 3D reference|0.00334|0.01340|2.006|
|Two outlets|0.05408|0.05364|−0.012|

Compare log-base-two slopes at the last octave. The nearest predicted class has centers 0, 2 and 4 with boundaries 1 and 3. With finite-frequency deviation below 0.1, bias below 0.1 and Gaussian block SD at most 0.8, 16 independent blocks give error below $6.34\times10^{-5}$ conditionally. Require the same completeness standard. The weakest ratio in that octave is about −68 dB in power. Characterize common-mode leakage, phase balance and noise floor before attempting classification. The smaller frequencies in the code check convergence. An acoustic free-field setup or access to a chamber is outside the electronics budget. No bench observations were made.

**Ranking.** Do A first for a low-cost check of the memory transfer, B next for the microscopic hypothesis and C for outlet calibration. A direct scientific test would reanalyze public detector strain with the linked transfer and realistic selection, likely weeks of waveform and inference work. No estimate of a decisive terrestrial gravity experiment follows from the analogue.
