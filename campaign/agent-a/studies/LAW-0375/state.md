# Can the same atomic excitation account for a recoil doublet and a force?

[Prior design](stateplan.md) · [400-bit Arb test](state.py) · [Results](state.log)

**Proposed discriminator.** Measure a free atom's absorption and stimulated-emission frequencies in two places. Use their ratio to predict how much faster the excited state should fall than the ground state. Keep the free-fall record separate. A common local frequency gain cancels in the prediction. A real conservative shift of the two level energies can still imitate the scalar. In the long-range benchmark the required sensitivity is prohibitive.

## A local spectral measurement

Use local inertial masses $m_g,m_e$ for the ground and excited atomic states, $D=(m_e-m_g)c^2$, $r=D/(m_g c^2)>0$, $f=r/(1+r)$ and $\nu_0=D/h$. Here $m_e$ refers to the excited atom, not the electron. The atom's mass includes binding. Assume local relativistic mass shells, a common conversion from energy and momentum to phase, and photon propagation at $c$.

Prepare two independent samples at rest. Measure the line center for absorption from the lower state and stimulated emission from the upper. Write $a=\nu_a/\nu_0$ and $b=\nu_b/\nu_0$. Squaring the outgoing four-momenta gives
$$
 (1+ra)^2-(ra)^2=(1+r)^2,\qquad
 (1+r-rb)^2-(rb)^2=1 .
$$
Thus $a=1+r/2$, $b=(1+r/2)/(1+r)$. The same data provide two different readings,
$$
 R=\nu_a/\nu_b=1+r=m_e/m_g,\qquad
 2\nu_a\nu_b/(\nu_a+\nu_b)=\nu_0 .
$$
The ratio removes a common multiplicative frequency gain. The harmonic mean retains it. As a separate check use an elastic Bragg transition of the ground state at net wave number $K=2\pi\nu_0/c$ set by independently checked optics. For $Q=\nu_{\rm recoil}/\nu_0$,
$$
 Q=\frac{\sqrt{1+r^2}-1}{r},\qquad R-1=\frac{2Q}{1-Q^2}.
$$
The difference frequency of the counterpropagating beams supplies the kinetic energy while their wave numbers add. Do not infer the Bragg difference frequency from the measured doublet. The formula assumes a ground-state atom initially at rest.

A two-level probe coherently connects $|g,p;n\rangle$ to $|e,p+h\nu/c;n-1\rangle$ for absorption, with the opposite momentum change and an extra photon for stimulated emission. Each ideal Ramsey interrogation reads a population $[1+\mathcal C\cos(2\pi\delta\nu T+\theta)]/2$. Use phase steps and frequency scans to fix fringe order. The sign convention for detuning can be reversed for emission. The motional branches must overlap at recombination. The two resonances are **not** obtained by simply reversing absorption on its moving product. That inverse transition is resonant at the original frequency. Prepare a new excited sample with its preparation recoil removed or independently measured. [Cold calcium spectra](https://arxiv.org/abs/physics/0401011) illustrate how recoil and pulse shape complicate fitted line centers.

Repeat each interrogation with both probe directions using identically prepared velocities. For a collinear speed $v$, the Doppler factors are $\sqrt{1-v^2/c^2}/(1\pm v/c)$. Their geometric mean is exactly one even if the two samples have different speeds. A transverse component defeats this cancellation. The program reverses probes at +3 and −2 m/s with a common gain 1.01. An extra transverse speed of 1 mm/s on only the absorbing sample at the upper station biases $\ln R$ by $-5.56\times10^{-24}$. Distribution widths, differing selection probabilities, wave fronts and pulse chirps also need independent controls.

The light supplies or receives $h\nu$ and $h\nu/c$. Preparation costs at least the excitation energy for a resting excited atom relative to a resting ground atom. Recoil compensation exchanges momentum with the preparation optics. Include bias fields, polarization and angular momentum exchange, optical supports, synchronized analyzer, detection and reset in the apparatus. For bosonic 88Sr, magnetic mixing enables the optical line. Changing the bias field between interrogation and free fall changes the Hamiltonian. Its level shift and gradient must be measured or extrapolated consistently.

## The held-out force

Use proper height $z$ increasing upward, a static lapse $N(z)$ and positive downward release acceleration $g_i$. Varying $-c^2\int m_i(z) d\tau$ gives, at rest relative to a static laboratory,
$$
 g_i=c^2\partial_z\ln(Nm_i),\qquad
 g_e-g_g=c^2\partial_z\ln R .
$$
Equivalently,
$$
 J=\ln[R(z_2)/R(z_1)]=\int_{z_1}^{z_2}(g_e-g_g)\,dz/c^2 .
$$
Predict the integrated difference from line centers alone. Sample it with interleaved releases at several heights and common Bragg pulses, reversing the effective wave vector. For uniform accelerations, a closed three-pulse interferometer has differential phase $k_{\rm eff}(g_e-g_g)T^2$ up to the direction convention. Read the two output populations. Matching the two interferometers requires control of release position, gravity gradients, diffraction phases, velocity, laser noise and state-dependent polarizability. For a varying source use static plateaus and subtract two complete measurements. A finite-time pulse experiment would require its own propagation and sampling kernels.

Define $g_D=c^2\partial_z\ln(ND)$, the redshift gradient expressed as an acceleration if the phase conversion is spatially constant. Set $\beta=g_D/g_g-1$. Then
$$
 g_e-g_g=f(g_D-g_g),\qquad
 \eta=\frac{2(g_e-g_g)}{g_e+g_g}=\frac{2 f\beta}{2+f\beta}.
$$
A separately linked clock compared with ground-state free fall tests this relation. A redshift anomaly defined against a geodetic reference $g_*$ instead measures $g_D/g_*-1$. If $g_g/g_*=1+\epsilon$, convert the observed anomaly $\alpha$ using $\beta=(\alpha-\epsilon)/(1+\epsilon)$. Gradients must be constant or averaged with the same weights. Earth rotation and kinematic terms must be removed consistently. A change of the common local energy-to-frequency conversion cancels in $R$ but adds its own gradient to the clock reading. The recoil and top-to-bottom spectroscopy tests have distinct nuisance parameters.

## What the measurements constrain

Use [BIPM 87Sr](https://www.bipm.org/documents/20126/288515313/87Sr_429THz_2025/bbd827f7-3e1e-5fbe-6bd8-0eadd9b5b674) and [88Sr](https://www.bipm.org/documents/20126/288515361/88Sr_429THz_2025/3d0db6ba-4c3f-2146-4bde-88a88b95c671) optical frequencies, [NIST isotope masses](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Sr), [atomic mass unit](https://physics.nist.gov/cgi-bin/cuu/Value?u) and [SI conversions](https://physics.nist.gov/cuu/pdf/wallet_2022.pdf). Vary mass inputs by twice the listed errors and the frequencies by ±1 Hz. The fractions $f$ are about $2.19275\times10^{-11}$ and $2.16789\times10^{-11}$ respectively. The ideal free-atom doublet splittings are about 9412 and 9305 Hz. These are calculated expectations.

| Record | Reported result | Separate twice-error screen |
|---|---|---|
| [88Sr dual free fall, 2026 preprint, eq. 2](https://arxiv.org/abs/2608.17576) | Absolute Eötvös ratio $(0.6\pm1.2)10^{-5}$ | Magnitude up to $3.0\times10^{-5}$, allowing $\lvert\beta\rvert$ up to about $1.38\times10^6$ |
| [87Sr Skytree, 2020](https://doi.org/10.1038/s41566-020-0619-8) | $\alpha=(1.4\pm9.1)10^{-5}$ | Conditional $\eta$ in $[-3.684,4.298]10^{-15}$ |
| [Transported 87Sr at two latitudes, 2026 preprint](https://arxiv.org/abs/2611.27588) | $\alpha=(4.3\pm4.6)10^{-5}$ | Conditional $\eta$ in $[-1.075,2.961]10^{-15}$ |

The last two rows take $\epsilon=0$, the same static profile and no additional clock anomaly. The latitude comparison uses a stationary reference and corrects the rotation contribution. These conversions do not replace a direct differential drop. The measurements use different isotopes or configurations. No joint confidence level is assigned. An earlier [rubidium superposition experiment](https://doi.org/10.1038/ncomms15529) probes additional quantum possibilities. The diagonal mass model here does not constrain off-diagonal couplings.

## One scalar and its rivals

Take the [0374 unscreened charges](../LAW-0374/force.md), $d=10^{-6}$, $q_g=.287945$ for 88Sr, and gap slope $q_D=1$ as an electronic approximation. Set $w=2d^2q_{\rm source}$ and $\partial_z\sigma=w g_N/c^2$ in a uniform Newtonian field. Then $q_e=(q_g+r q_D)/(1+r)$ and $\beta=(q_D-q_g)w/(1+q_gw)$. The code uses exponential changes of the ground mass and gap, keeping the variation of $f$ when integrating. The alloy columns below are hypothetical uniform source contributions of $10^{-7}$ m/s² each in isolation. In an Earth laboratory the denominator for a total Eötvös ratio would include Earth.

| Source | $g_e-g_g$ in m/s² | $J$ over 1 m |
|---|---:|---:|
| Earth at 9.81 m/s² | $8.64\times10^{-23}$ | $9.62\times10^{-40}$ |
| Ti alloy | $8.85\times10^{-31}$ | $9.85\times10^{-48}$ |
| Pt alloy | $8.92\times10^{-31}$ | $9.92\times10^{-48}$ |

On Earth the benchmark $\eta=8.81\times10^{-24}$ is over 18 orders below the direct screen. For first-order Bragg pulses at 813.4276 nm and $T=5$ ms, the differential phase is about $3.34\times10^{-20}$ rad. Even ideal one-second Ramsey probes with unit contrast fare poorly. For $n$ independent atoms per setting and midpoint operation the single-frequency fractional error is approximately $1/(2\pi\nu_0 T\sqrt n)$. Eight settings enter $J$ with weights of magnitude one half, giving about $2.38\times10^{48}$ atoms in total for signal-to-noise one. This resource estimate ignores motional dephasing, optical linewidths and the difficulty of remaining local for one second.

1. A common multiplicative spectrometer drift alone cannot produce $J$. A differential gain $e^J$ on one line at one station reproduces the spectral prediction. A separately controlled drop can reject that rival. A 1 ppm kinetic curvature change in the Bragg channel alone biases the reconstructed mass defect by about 1 ppm. See [0372](../LAW-0372/phase.md) and [0373](../LAW-0373/recoil.md) for hidden work and action conventions. Independent momentum and energy calibration remain necessary.
2. A physical perturbation that changes the rest gap at fixed ground mass by the fraction $\exp[(1-q_g)\Delta\sigma]-1$ reproduces the mass ratio. In the Earth example this needs a frequency change of just $1.90\times10^{-14}$ Hz over a metre. If it is a true contribution to the moving atom's rest energy, its gradient also reproduces the differential force. A second common potential can match the ground-state reference. A trap potential acting only during spectroscopy generally fails that transfer. Vary field strength, polarization, interrogation timing and source shielding independently.
3. These identities test conservative level dynamics, including theories with several scalar fields. They cannot count mediators. [Roura](https://doi.org/10.1103/PhysRevX.10.021014), [atom-interferometric redshift proposals](https://arxiv.org/abs/2001.09754) and [quantized clock analyses](https://arxiv.org/abs/2104.14391) precede this test. The [December 2026 lattice proposal](https://arxiv.org/abs/2612.16222), especially eqs. 7–8, already connects recoil, redshift and differential state coupling. Here the independent prediction uses two free-atom line centers and a spatial derivative. No priority claim is made.

Durations are counted against supplied oscillators. Spatial derivatives require an independently calibrated baseline, and the model supplies the lapse, local dispersion and field profile. A fundamental metric with identical records remains possible.
