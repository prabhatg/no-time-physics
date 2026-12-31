# What the measurements test

[Protocol](gate.md) · [Microscopic extension](lattice-gate.md) · [Timing control](timing-gate.md) · [Summary inputs and calculations](scores.py) · [Output](scores.log)

## Accelerator electrons and the collective wave

The [model](model.md) without a stable saddle already fails as a candidate vacuum. For the conditional speed test impose the homogeneous state, a unit-charge electron with balanced gap, measured long-range coupling and no changes to the calculated phase stiffness ratio. Evolve the electron branch with slope parameter one up to LEP energies and the photon with low-frequency speed v. Ordinary energy and momentum addition permit soft emission when the electron group speed exceeds v,

$$ E_{\rm th}=m_e/\sqrt{1-v^2},\qquad
 1-v \lesssim 1-\sqrt{1-(m_e/E_{\rm beam})^2}$$

where the inequality is the requirement for **no** soft emission at the beam energy. The electron and photon can exchange longitudinal momentum with a small radiative angle while conserving energy. This is a vacuum test only if the graph medium is the vacuum, its rest frame is effectively the measurement frame and the charged state couples to real photons. A neutral quasiparticle in a material has no such identification.

[Hohensee et al., Eq. 10](https://arxiv.org/pdf/0904.2031#page=3) use 104.5 GeV LEP electrons and positrons and give a one-sided $1.2\times10^{-11}$ constraint on the corresponding small isotropic mismatch. The direct speed difference allowed kinematically at that energy is $1.196\times10^{-11}$. [Altschul](https://arxiv.org/abs/0905.4346) uses synchrotron radiation in the small-perturbation regime. We do not extend that expansion to large deficits.

| Diagnostic | Result |
|---|---:|
| $m_e/E_P$, using 0.510999 MeV and $1.22089\times10^{19}$ GeV | $4.18546\times10^{-23}$ |
| $K_E,\ K_B$ per flavor | 1.763534311, 1.746527705 |
| $v=\sqrt{K_B/K_E}$ | 0.9951665795 |
| Soft emission threshold | 5.204 MeV |
| Required additive magnetic coefficient per flavor | +0.01700660619 |
| Relative tolerance on that correction for a symmetric $1.2\times10^{-11}$ speed target | $2.49\times10^{-9}$ |
| Identical flavors, inverse coupling per flavor | 22.0541 |
| Formal multiplicity for observed inverse coupling 137.036 | 6.2136 |

The multiplicity is neither even nor integral. At such small N the leading large-N calculation lacks precision control. This is a warning about matching charge, not an exclusion from the last digits of α. Changing only the common hopping rate or multiplicity leaves v unchanged. Lowering the gap until the leading logarithm alone hides the difference would require $\ln(\Lambda/m_e)$ of order $2.1\times10^{10}$ and destroy the charge calibration. The [charge-calibrated analytic bound](model.md) independently rules out this dilution strategy for the stated response class.

**Would the beam actually slow?** Assume the transverse mode carries the measured electromagnetic charge in the 500–1000 eV interval. At these energies both recoil relative to 104.5 GeV and the frequency relative to the electron gap are small. The classical soft-photon limit for a locally straight path gives

$$
 \frac{dW}{dx}\simeq
 \frac{\alpha}{2\hbar c_\gamma}(\epsilon_2^2-\epsilon_1^2)
 (1-v^2/\beta_e^2).
$$

Here $\beta_e$ is the electron velocity in matter units, and $c_\gamma$ converts to laboratory units. This is the ordinary Frank–Tamm expression for a nondispersive linear response in photon units. It gives an additional 134 MeV/m for the benchmark while the electron is highly relativistic. [CERN's LEP2 parameters](https://indico.cern.ch/event/240814/contributions/524348/attachments/407918/566665/rf_tlep_ws4.pdf#page=25) give 3.4 GeV per 26.7 km turn with about 3.5 GV total RF voltage. Just 30 m of this emission would cost about 4 GeV. No extrapolation of a constant loss beyond the beam energy is needed. This is a conditional order-of-magnitude witness, not a fit to the RF data. A frequency-dependent vertex, absence of a pole, different charged-particle dispersion or a different phase invalidate that mapping and need independent tests.

## Real pairs and the microwave sky

The [Haystack analysis](beam.md) finds an excess of $3.24\times10^{11}$ over even the finite-periodic allowance for four propagating free states. We also tested low intensities. For isotropic specific intensity $I_\nu$, set $F=\pi\int I_\nu d\nu$, $H=\pi\int I_\nu d\nu/\nu$, so the candidate number flux is $2H/h$. Applying the free-channel bound to those incoming states requires

$$g\ge\frac{81c^2}{4\pi h}\frac{H^4}{F^3}.$$

The same result follows from the full-volume fermion upper density $4\pi g E^2/(h^3c^3)$ with $F=cu/4$ for isotropic massless propagation. For a unidirectional density inference using only $I\le cu$ and the same energy per pair in the density, the analogous cap on I is four times the plane result. The laboratory failure is robust even to this relaxation. A selected spectral interval requires a positive subpopulation carrying the corresponding count and energy, as for an incoherent ensemble of real pairs. No such positive decomposition is assumed for collective gauge fields or virtual lines.

[The data](firas.csv) reproduce the first four columns of the 43-row [NASA LAMBDA FIRAS v1 table](https://lambda.gsfc.nasa.gov/data/cobe/firas/monopole_spec/firas_monopole_spec_v1.txt). The [release notes](https://lambda.gsfc.nasa.gov/product/cobe/firas_monopole_spect.html) explain the reconstruction from a 2.725 K blackbody and measured residuals. Use $10^{-20}$ SI per MJy and multiply wavenumbers in inverse cm by $100c$. The [analysis](firas.py) uses trapezoids between centers and the [Fixsen et al. lag correlations](https://arxiv.org/pdf/astro-ph/9605054#page=11), $C_{ij}=s_is_j Q_{|i-j|}$. We propagate the gradient of the bound using this covariance and separately shift the temperature by ±1 mK.

* All centers from 68.05 to 639.46 GHz give a minimum g of 2.454. This single pooled inequality permits four. A full theoretical blackbody extended to zero and infinity gives 4.940, which is a model calculation.
* The [42 exploratory prefixes](firas.log) include 68.05–122.32 GHz, giving 5.233. The highest prefix result is 5.308 at 136.11 GHz. A positive subpopulation can fail even if the whole sample passes because high energies increase the available energy budget.
* For a conservative check set $L/h=62$ GHz. The dual kernel $2L/(h\nu)-1$ is positive through the fifth center. Assuming the radiance between these increasing centers never falls below its left endpoint, integrate this kernel exactly on each segment using the left radiance. The resulting lower bound on g is 4.81446. The nominal propagated residual error is .000212. A −1 mK shift and a 3.617 standard-error downward shift leave 4.810. The latter uses a two-sided Gaussian .025 allocation divided between two comparisons and 42 prefixes. A sufficient Gaussian error for 90% power against four in this design is .166. Selection of the tangent and the interpolation assumption are exploratory and not covered by this adjustment.

The calibration, common blackbody component, frequency response, spectral smoothness, detector theory and energy-to-count law dominate interpretation. FIRAS did not count constituent fermions. Do not turn the small residual errors into discovery significances or combine the sky and beam as independent likelihoods.

## The opposite-shear experiment

This is the separate [continuum version](phase.md) with species-covariant matching. Two equally weighted inverse momentum metrics $I\pm s(XY^T+YX^T)$ give speeds 1 and $\sqrt{1-s^2\sin^2\theta}$. The first-order material shear cancels in the photon. The half splitting $\sigma=s^2\sin^2\theta/4+O(s^4)$ is linearly polarized, parity even and quadrupolar. In the [spherical SME convention](https://arxiv.org/abs/0905.0031), the principal-axis pattern is proportional to the spin-two harmonic with j=2, m=0. Rotations preserve its norm. To leading order

$$
 A^2=\sum_m |k^{(4)}_{E2m}|^2=\int\sigma^2 d\Omega=2\pi s^4/15 .
$$

This differs from the Cartesian tensor norm in phase.log by a normalization factor $\sqrt{4\pi/5}$. For marginal absolute endpoints $b=(b_0,b_{1R},b_{1I},b_{2R},b_{2I})$ the simultaneous box can contain only $A^2\le b_0^2+2\sum_{i=1}^4 b_i^2$. Reality fixes negative m. Use [Friedman et al., Table III](https://arxiv.org/pdf/2003.00647#page=14) and [Gerasimov et al., Table 2](https://arxiv.org/pdf/2104.00238#page=17), with conservative magnitudes (2.9,2.9,2.1,4.0,3.3) times $10^{-34}$ and (2.9,1.8,1.4,3.0,1.4) times $10^{-35}$ respectively. The latter bounds use marginal 5th and 95th percentiles. These are comparisons to published boxes, not joint exclusions at a known confidence level.

| Supplied scale M, $s=M/E_P$ | Predicted A | Ratio to 2020 box norm | Ratio to 2021 box norm |
|---|---:|---:|---:|
| Electron | $1.13\times10^{-45}$ | $1.21\times10^{-12}$ | $1.78\times10^{-11}$ |
| Neutron | $3.83\times10^{-39}$ | $4.09\times10^{-6}$ | $6.01\times10^{-5}$ |
| 100 GeV | $4.34\times10^{-35}$ | .0463 | .680 |
| 173 GeV | $1.30\times10^{-34}$ | .139 | 2.036 |

The tighter box cannot contain the 173 GeV pattern at any orientation. Its norm threshold corresponds to 121.24 GeV. For 100 GeV, explicit axis witnesses in scores.py fall inside even the signed intervals for either overall sign convention. This is a necessary-condition test with arbitrary triad. It does not identify a top-quark shear, and multiple additional sectors can cancel the quadrupole. The [six-shear example](phase.md) leaves isotropic light with a changed speed.

## Timing and polarization control requested by Agent B

The [pair](pair.md) fails before scoring. For the formal equal-share phase on the two [symmetric words](../LAW-0503/ordering.md), positive helicity energies coincide and $2\epsilon(K/2)$ reduces the leading relative spinor error by factors 4 and 16 respectively. Rotation vanishes regardless of pitch. All five rounded 95% intervals in [Wei et al., Table 1](https://arxiv.org/pdf/2503.18277#page=5) include zero, one at an endpoint. With identical emission and detector parameters the polarization likelihood ratio to ordinary propagation is exactly one for every possible data set. At size .025 the power against this rival is .025.

Along a body diagonal at supplied Planck pitch the group shifts are $-(E/E_P)^2/6$ and $+13(E/E_P)^4/54$. Under the convention in [Mlodinow and Brun, Eq. 3](https://arxiv.org/pdf/2506.20136#page=4), the quadratic effective scale is $3E_P$, about $5.31\times10^7$ times the quoted subluminal lower limit from GRB 221009A. The quartic shift is only $1.08\times10^{-61}$ at 10 TeV and has no direct quadratic score. These plane-wave estimates assume that particular direction and propagation history. No pitch was derived. The linear bound for another automaton does not transfer. No raw burst likelihood or identifiable timing power was obtained.

For comparison, retain LAW-0503's rejected [F](../LAW-0503/sky.md) and [S](../LAW-0503/clocks.md). The 266 factor refers to the 36 broadband **optical** directions, separately from the burst check. The $1.7\times10^8$ factor is conditional on the original neutron interpretation of the neon experiment. Neither control is reinstated.
