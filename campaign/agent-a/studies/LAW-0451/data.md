# Measured particle and gravity tests

[Decision before numerical scoring](gate.md) · [Inputs and calculations](score.py) · [Results](score.log)

The classical rule has one tension. At the charge-winding symmetric exterior $\phi=0$, take $|Q|=1$ with $|N|=1,2,3$ for electron, muon and tau. Set the sign of electric charge by $Q$. Use the electron rest energy 510998.9507 eV to set $\sqrt\mu=M_e/\sqrt{8\pi}=101929.54$ eV. Use the reduced Compton length in converting $R_*$. The normalization fixes the tension but neither $F$ nor the transverse thickness. No free scalar normalization can change the ratios in a fixed uniform exterior.

## Spectrum

|Absolute Q, N|Classical mass in electron units|Loop radius, fm|Scalar slope|Angular momentum in ℏ|
|---|---:|---:|---:|---:|
|0, 1|.7071|546.1|+1|0|
|1, 0|.7071|546.1|−1|0|
|1, 1|1|772.3|0|1|
|1, 2|1.5811|1221.1|.6|2|
|1, 3|2.2361|1727.0|.8|3|
|2, 2|2|1544.6|0|4|

The first pure-charge loop is lighter than the electron, with no topological winding. The pure winding has no rotating phase. Neither was hidden to make a three-family fit. The standard [CODATA table](https://physics.nist.gov/cuu/pdf/all.pdf) used here gives muon/electron **206.7682827 ± .0000046** and tau/electron **3477.23 ± .23**. These are reference measurements, not forecasts. The lower two predictions miss by factors of about 131 and 1555. In fact for *any* uniform positive stiffness at fixed tension and charge the ratio satisfies

$$
\left(\frac{M_{1,N}}{M_{1,1}}\right)^2=1+(N^2-1)w,\qquad 0\le w\le1.
$$

Even tuning the relative winding weight cannot exceed 2 and 3. The local Fisher information on $w$ at $1/2$ from these respective errors is $4.25\times10^{10}$ and 60.49. This measures slope sensitivity in a failed family. The restricted [radial quantization](clocks.md) with its own electron calibration instead gives 1.3929 and 1.8804. Full string quantization would be a new model. An unwarranted reassignment to large winding numbers is excluded from this comparison.

## Spin, magnetism and size

The probe assignment is uniform minimal coupling of the compact phase to electromagnetism with total charge $eQ$. In equilibrium the ratio of spatial current to charge density in magnitude is $|k/w_\theta|=|N e^{2\phi}/Q|$, where $w_\theta$ is the phase rate. The loop dipole magnitude is $|eQ| R_* |k/w_\theta|/2$. At the symmetric fundamental point $J=\hbar$ and the moment is **two Bohr magnetons**. A gyromagnetic factor of two for a classical spin-one circulation is not the observed spin-half electron. [Fan et al.](https://arxiv.org/abs/2209.13084) measured $-\mu_e/\mu_B=1.00115965218059(13)$. The ordinary compact scalar has no fermion sign or anomalous moment calculation. These are comparisons of the frozen classical assignments, not a precision quantum prediction.

A thin uniform ring averaged over orientations gives charge form factor $\sin(pR)/(pR)$ in natural units and rms radius $R$. At fixed orientation the transverse factor is $J_0(p_\perp R)$. The first zero scale is set by $1/R$, about .2555 MeV for the electron before factors of order unity. A point-particle expansion is invalid at collider momentum. The [PDG contact table](https://pdg.lbl.gov/2025/listings/rpp2025-list-quark-lepton-compositeness.pdf) quotes multi-TeV bounds for specified chiral four-fermion operators, for example 8.5 and 9.5 TeV for the two signs of the LL $ee\mu\mu$ interaction with $g^2/(4\pi)=1$. Converting $\hbar c/\Lambda$ into a confidence bound on a ring radius would be unjustified. No scattering likelihood is assigned without spin, inelastic and production amplitudes.

**Independent low-momentum check, exploratory.** Treat the electron conditionally as a rigid isotropically averaged shell, with a point proton and otherwise conventional reduced-mass hydrogen wavefunctions. Inside $R$ the Coulomb perturbation is $\alpha_{\rm em}(1/r-1/R)$ in natural units and outside it vanishes. The radius is .01459 reduced Bohr radii, within the small-size regime. Direct first-order integration gives +114.91 GHz for 2S, +29.49 kHz for 6P. The resulting −114.91 GHz transition shift is enormous compared with the sub-kHz agreement in [2026 2S–6P spectroscopy](https://arxiv.org/abs/2602.14980). This check holds the standard atomic inputs fixed and neglects deformation and a proton shell. A new atomic fit or an inferred electron radius from those data cannot be claimed.

The frozen opposite-charge fundamental loop would also give the electron's mass and 772.3 fm radius for the proposed proton. This makes it an opposite-charge partner rather than a distinct baryon. Even allowing an independent proton-mass calibration gives .42062 fm. The same 2026 hydrogen determination gives .8406 ± .0015 fm under ordinary atomic theory. These radius comparisons are conditional on a conventional electron and the elastic distribution. They are separate diagnostics, not a combined fit with the electron-shell example.

## Equivalence gates

* **Inertia.** Lorentz covariance for a closed system predicts $1-\Delta mc^2/E=0$ when transition energy, recoil and fields are counted. [Rainville et al.](https://doi.org/10.1038/4381096a) give $(−1.4\pm4.4)\times10^{-7}$. The residual is .318 standard deviations. Standard relativity makes the same prediction, hence Bayes factor 1.
* **Free fall.** Identical scalar charge-to-mass ratios give equal acceleration toward an imposed source. When all charges vanish there is no scalar fall to normalize. A separate extreme proxy assigns measured proton and electron masses to balanced loops with zero slope, and measured neutron weights to pure-winding loops with slope one. Approximate neutron mass fractions by 26/48 and 117/195, ignoring binding corrections and alloy composition. For scalar-only acceleration the predicted Ti–Pt Eötvös ratio is −.10219. [MICROSCOPE](https://arxiv.org/abs/2209.15487) gives $(−1.5\pm2.3_{\rm stat}\pm1.5_{\rm sys})\times10^{-15}$. This independently vetoes the proxy. It is not a prediction for all possible nuclei.
* **Clock versus fall.** Treat the breathing mode as the physical clock with the same response as the gravitating test body. After the conventional velocity correction the scalar-only model predicts a fractional redshift anomaly of −2. [The Galileo eccentric-orbit measurement](https://arxiv.org/abs/1812.03711) gives $(+.19\pm2.48)\times10^{-5}$. The measurement involves hydrogen masers, orbit modeling and ordinary light propagation. It tests this explicit clock correspondence. If an additional metric contribution provides the remaining acceleration and both fields add linearly, the anomaly would be $-2f_s$ for like-sign scalar fraction $f_s$. A conservative Gaussian envelope is $|f_s|\le2.53\times10^{-5}$ at 95%. No general bound for arbitrary maser couplings follows.

## Statistical scale of rejection

For a Gaussian summary $y\pm s$, log likelihood relative to a point $r$ is $[(r-y)^2-(p-y)^2]/(2s^2)$. The saturated point $r=y$ is only a residual diagnostic. For an evidence comparison we separately integrate normalized log-uniform mass-ratio priors on $[1,10^4]$, log-uniform radius prior on $[.01,1000]$ fm and uniform moment magnitude on $[0,3]$ Bohr magnetons. Quadrature uses 12 standard errors on each side of the observation. For fall and clock use the zero-anomaly point. Equal prior model odds.

|Test|Natural log Bayes factor H14 over reference|
|---|---:|
|Muon mass ratio|−9.95 × 10¹⁴|
|Tau mass ratio|−1.14 × 10⁸|
|Classical electron moment|−2.95 × 10²⁵|
|Proton radius with extra mass calibration|−39,189|
|Neutron-only weight proxy|−6.92 × 10²⁶|
|Radial clock as gravitational standard|−3.25 × 10⁹|

These formal Gaussian extrapolations summarize failure scales. They have no calibrated extreme tails and exclude unmodeled theory errors. The mass ceiling, wrong spin and clock sign are stronger diagnostics than the exact magnitude of any such number. Shared data and mutually different mappings are not multiplied. No new experimental measurements.
