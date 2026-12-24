# A nucleon test using its internal stress

## One scale for each model

The [review 971 addendum](addendum.md) fixes the proton mass M=938.27209 MeV, with $\hbar c=197.3269804$ MeV fm. No radius is fitted. Compare two static approximations in flat spacetime. Neither model has an adjustable residual parameter after imposing its own dimensionless assumptions. All numbers below are conditional on a rigid three-dimensional Breit-frame interpretation. Full boost and interaction currents are absent.

**Thin H21 wall.** With the scalar and carrier at the same radius let W be the surface energy, $E(R)=\sqrt{P^2+1/R^2}$ and $S=\delta(r-R)/(4\pi R^2)$. Occupied energy density averaged over spin is $MS$. With no radial traction and no bending moment, the rotationally symmetric membrane stress is

$$
T_{ij}=\left[-W-\frac{R}{2}\frac{dE}{dR}\right]S(\delta_{ij}-n_i n_j).
$$

The carrier term follows by virtual work under an area change at fixed P. For a stationary radius $2W+RE'=0$. The tangential stress cancels **pointwise**, so the total pressure $p=T_{ii}/3$ and shear in $T_{ij}=p\delta_{ij}+s(n_i n_j-\delta_{ij}/3)$ both vanish. Hence $\int r^2p\,dr=0$ and $D(0)=M\int d^3r\,r^2p=0$. There is no pressure node. The virial condition is necessary but cannot by itself prove stability or a negative D. This distribution lacks strictly positive radial internal force. A positive radial breathing stiffness does not repair this issue.

Take $t=-Q^2$, $z=QR$, $\tau=Q^2/(4M^2)$. The energy form factor normalized to M is $F_E=j_0(z)$. A rigid spin current proportional to $\mathbf s\times\hat r$ on the same shell has normalized magnetic-type angular factor $3j_1(z)/z$ by Fourier transformation. This is an ansatz for the full momentum density. The total conserved spin-half EMT in our Breit convention has $F_E=(1+\tau)A-2\tau J+\tau D$. Thus

$$
D(t)=0,\quad J(t)=\frac{3j_1(z)}{2z},\quad
A(t)=\frac{j_0(z)+2\tau J(t)}{1+\tau}.
$$

At $Q^2=0$ the values are $A=1$, $J=1/2$. At 0.5 GeV² they are 0.74230 and 0.41670. Both charge and energy rms radii are R=0.37178 fm. The model predicts neither quark nor gluon fractions.

**A stress rival that preserves integrated balance.** Add $(\partial_i\partial_j-\delta_{ij}\nabla^2)f$ with smooth localized f. Its divergence vanishes, $\delta p=-2\nabla^2f/3$, and $\delta D(0)=-4M\int f\,d^3r$. A positive Gaussian gives inner repulsion and outer attraction, with its width selecting the node. This static conserved-stress counterexample need not come from the original Hamiltonian. A covariant curvature improvement would change the energy form factor too. It shows why neither spectroscopy nor the integrated equilibrium condition fixes a general D-term.

**MIT control.** Three massless lowest-mode quarks with the [MIT boundary](https://doi.org/10.1103/PhysRevD.9.3471), no hyperfine or center corrections, $j_0(x)=j_1(x)$, $x=2.042787$. Equilibrium gives $L=4x/M$, quark energy $3M/4$, bag energy $M/4$. At $u=r/L$ set $f=j_0(xu)^2+j_1(xu)^2$, $I=\int_0^1 u^2 f\,du$. The normalized quark density is $f/(4\pi L^3 I)$ inside, zero outside. With $B=M/(4\cdot 4\pi L^3/3)$, $p=\rho_{\rm quark,energy}/3-B$ inside, so the volume integral vanishes. Shear follows from $p'+2s'/3+2s/r=0$ with regular center, $s(r)=-3p(r)/2+9\int_0^r u^2p(u)du/(2r^3)$ including the surface step. The pressure changes sign at $r=1.296$ fm. With $b=\int u^4 f\,du/I$, $D=(ML)^2(b-3/5)/4=-1.14520$, agreeing with the [bag calculation](https://doi.org/10.1103/PhysRevD.101.034013). The rms charge and mass radii are $L\sqrt b$ and $L\sqrt{3b/4+3/20}$. The axial charge uses the spin-flavor factor 5/3 times the normalized upper probability minus one third of the lower. The trace density comes entirely from the constant bag. This is a minimal comparison, not a precision bag fit.

## Existing data

[Code](gravity.py) · [Values](gravity.log). For each scalar summary $y\pm s$, the log likelihood relative to a perfect prediction is $-(p-y)^2/(2s^2)$. With equal model odds and both prescriptions fixed after the mass calibration, the difference is ln BF for wall over bag. These are conditional single-summary comparisons. The last two columns below give log likelihood relative to peak and log Bayes factor. Errors on theory are absent except where a design width is specified. Extreme log penalties show failures of fixed numbers. They do not measure confidence in exclusion of all interacting bags.

|Test|Reference|Wall|Bag|ln L wall / peak|ln BF|
|---|---:|---:|---:|---:|---:|
|[Charge radius](https://physics.nist.gov/cgi-bin/cuu/Value?rp) fm|0.84075 ± 0.00064|0.372|1.253|−268476|−61316|
|[Axial charge magnitude](https://pdg.lbl.gov/2023/listings/rpp2023-list-n.pdf#page=11)|1.2754 ± 0.0013|0.333|1.088|−262571|−252216|
|[Delta minus nucleon](https://pdg.lbl.gov/2025/tables/rpp2025-tab-baryons-Delta.pdf) MeV|293.73 with 10% design width|436.21|0|−11.77|+38.23|
|Same, relaxed radius|same|352.18|0|−1.98|+48.02|
|[Total lattice D, dipole](https://arxiv.org/pdf/2310.08484#page=4)|−3.87 ± 0.97|0|−1.145|−7.96|−4.01|
|Same lattice, z fit|−3.35 ± 0.58|0|−1.145|−16.68|−9.46|
|[Dispersive total D](https://doi.org/10.1038/s41467-025-62278-9)|−3.38 with 0.35 conservative width|0|−1.145|−46.63|−26.25|
|Same dispersive trace radius, fm|0.97 ± 0.03|0.372|1.331|−198.82|−126.37|

Reject the minimal wall nucleon. The comparison bag itself gives unrealistic radii. It has degenerate nucleon and Delta without a hyperfine force. The 10% width is the earlier review's diagnostic tolerance, not a PDG mass error. The $j=3/2$ state has no derived isospin 3/2 or parity assignment. Even the relaxed trial misses that tolerance. The mass, trace, mechanical and electric radii are different observables. The two lattice fits share data and finite-volume, spacing and renormalization limitations.

### Conditional sector checks

Quark and gluon tensors separately exchange forces and may have an extra metric form factor. **There is no model-independent sector likelihood.** For a sensitivity test only, impose identical normalized shapes and equal shares for both models at one scale, suppress extra terms, and take $D_g=D_q=D/2$, $C_g=D_g/4$. Compare the tripole-equivalent slope $m_A=\sqrt{18}\hbar c/r_A$ for the gravitational A form factor, where $r_A^2=r_E^2+3D(\hbar c)^2/(2M^2)$ from the above Breit identity. This A radius is not the weak axial radius. The two photoproduction extractions are alternative fits to the same data. The slope test uses tripole shape only at the origin.

|Reference or assumption|Data|Wall|Bag|ln L wall / peak|ln BF|
|---|---:|---:|---:|---:|---:|
|[Duran et al.](https://arxiv.org/abs/2207.05212), holographic gluon mass radius fm|0.755 ± 0.035|0.372|1.273|−59.94|+49.48|
|GPD alternative fm|0.472 ± 0.042|0.372|1.273|−2.85|+178.90|
|Holographic $m_A$ GeV|1.575 ± 0.059|2.252|0.674|−65.80|+50.86|
|GPD $m_A$ GeV|2.71 ± 0.19|2.252|0.674|−2.91|+54.52|
|Holographic $C_g$|−0.45 ± 0.132|0|−0.143|−5.81|−3.11|
|GPD $C_g$|−0.20 ± 0.11|0|−0.143|−1.65|−1.52|
|Lattice quark D, dipole|−1.30 ± 0.49|0|−0.573|−3.52|−2.42|
|Lattice gluon D, dipole|−2.57 ± 0.84|0|−0.573|−4.68|−1.85|
|[CLAS 2018](https://doi.org/10.1038/s41586-018-0060-z), leading $d_1$|−2.04 ± 0.14 stat ± 0.33 syst|0|−0.716|−16.19|−9.37|

For the last row only, identify the reported leading coefficient with $5D_q/4$ and combine errors in quadrature. Flavor weighting, truncation and scale matching are additional assumptions. The reconstructed pressure changes sign near 0.6 fm. The minimal wall cannot give a sign change. The MIT total node and quark extraction cannot be equated without the sector assumptions. No independent likelihood is assigned to the pressure curve, for which we lack a full covariance and consistent individual-stress matching. See [subsequent DVCS analysis](https://doi.org/10.1140/epjc/s10052-024-13737-y), [recent gluon work](https://arxiv.org/abs/2610.38505) and [the photoproduction table](https://indico.jlab.org/event/856/contributions/14560/attachments/11223/17252/20240612-JLUO-Joosten.pdf#page=16). Do not multiply the above scores or interpret relative preference over a failed rival as confirmation.

## Independent gravity checks

The two [tensor completions](network.md) give attractive Yukawa strengths 0.67820 and 0.05642 under their different assumptions. Reuse the [LAW-0389 table](../LAW-0389/lee.tsv) copied [here](lee.tsv) from the [0388 source analysis](../LAW-0388/gravity.md) and [Lee et al.](https://arxiv.org/abs/2002.11761). At a fixed force range 50 μm the direct trial exceeds the positive 95% ceiling 0.494. At 45 μm it is below 0.699. For the stress trial the corresponding bracket is 110–130 μm. At 50 and 130 μm respectively the fixed log likelihood ratios against zero are −5.38 and −2.18, with flexible log evidence −1.24 and −1.31 for a multiplier uniform on [−2,2]. These use Gaussian profile approximations at each range separately. The contour is the primary test. These macroscopic trials already violate the nonoverlap calibration and extrapolate the continuum through one cell. The nucleon-scale trial is far below the experimental range.

Universal metric coupling makes the ideal leading Eötvös parameter zero. That assumption alone provides no microscopic guarantee at $10^{-15}$ once binding, support, radiative corrections and density-dependent normalization are included. [MICROSCOPE](https://arxiv.org/abs/2209.15487) reports $(-1.5\pm2.3\pm1.5)10^{-15}$. A trial $+10^{-15}$ has log likelihood ratio −0.265 against zero. The two universal linear models tie. The compactness and background inconsistency remain independently fatal to the literal matter medium.
