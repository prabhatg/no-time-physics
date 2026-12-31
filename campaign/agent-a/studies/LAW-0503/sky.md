# A test that allows every orientation

[Hypothesis F](gate.md) · [Signed sequences](ordering.md) · [Optical inputs](optical.csv) · [Reanalysis](sky.py) · [Output](sky.log) · [Individual burst](burst.md)

![Directional limits compared with the Planck-scale proposal, and residual phase-speed errors for alternative sequences](test.svg)

## Physical assignment

The experimentally distinctive addition is a fixed chronological word with pitch $c\tau$ and $\hbar/\tau=E_P=1.22089\times10^{19}$ GeV. The ordinary low-energy speed of light, action scale and Newton constant are inputs. Identify the observed helicities with the two transverse positive branches of the [displayed free walk](wave.md), keeping coherence and a fixed comoving triad. Assume the pitch is fixed in local physical units and standard cosmological redshift at leading order. Contributions from peculiar motion, changing orientation, plasma, source effects and detector response have not been jointly fit.

For M=1 and A=1, in units $\hbar=c=1$, the two energies at common p differ by $-p^2 n_xn_yn_z/E_P$ up to orientation convention. Their radial group-speed difference in units of c is twice that relative energy splitting. Polarization rotates by **half** the relative phase. In the convention of [Kislat and Krawczynski, Eqs. 4–7](https://arxiv.org/pdf/1701.00437#page=2),

$$
\Delta\psi=(E_1^2-E_2^2)L(z)\,\gamma(n),\quad
L(z)=\int_0^z(1+t)\frac{dt}{H(t)},\quad
\gamma(n)=\pm\frac{n_x n_y n_z}{2E_P}.
$$

Using the incoming direction instead of the direction to the source reverses the sign. All bounds here use magnitudes. This is an effective leading vacuum propagation parameterization. It says nothing about gravitational-wave parameters or the consistency of a full Standard-Model Extension. The three-axis product is harmonic and homogeneous of degree three, so it lives entirely in the seven real octupole harmonics. Its squared mean over the unit sphere is 1/105 by isotropic sixth moments. Its absolute maximum is $1/\sqrt{27}$. Consequently the angular RMS of γ is $3.99667\times10^{-21}$ GeV⁻¹ in **every** orientation. One source may have zero effect. Averaging signed angles over the sky would also give zero.

## Simultaneous bound without knowing the axes

Use a real basis $Y$ normalized to unit spherical mean square. At each source take its row of seven harmonics. Write $\gamma=Yv$, $|v|=g$ equal to the RMS above, and let $b_i$ denote its published directional limit. Form $D=\mathrm{diag}(g/b_i)$ and $X=DY$. For any orientation,

$$
\max_i |\gamma_i|/b_i \ge \sigma_{\min}(X)/\sqrt{N}.
$$

Proof. The Euclidean norm of the vector of ratios is at least the smallest singular value, and at most $\sqrt N$ times its largest absolute entry. The minimization even permits octupoles that cannot arise from a rotated triad. To permit cancellation by arbitrary monopole, dipole and quadrupole terms with the same energy dependence, replace X by its residual after orthogonal projection off their nine **weighted** columns. Orthogonal projection cannot increase the norm. An unrelated octupole of opposite sign could cancel everything. We check both harmonic designs against their Legendre addition kernels, leave out each sightline and repeat all two-source deletions in the broadband sample.

**Data.** [2017 source tables I and II](https://arxiv.org/pdf/1701.00437#page=6), in printed order, using all rows separately by table. We transcribed RA and declination in degrees, redshift, and the last column scaled by $10^{-27}$ or $10^{-24}$ GeV⁻¹. For Table II we also transcribed the polarization percentages and parenthesized errors. We retain the published numerical limits, including row 15 of I whose last two columns appear inconsistent at its redshift. Deleting rows 15 and 26 still gives a ratio above 65,700 with lower modes free. A common object PKS 1124−186 has different tabulated declinations. We do not multiply the samples as if independent.

| Sample | Lower bound on worst ratio | Also allow nine lower harmonics | Smallest such bound after any one deletion |
|---|---:|---:|---:|
|27 spectropolarimetric directions|339,556|77,014|44,409|
|36 broadband measurements|266.08|76.18|52.92|

After deleting any two broadband sources, the last type of bound is still at least 35.73. If the quoted directional limits apply, an M=1 Planck word cannot be hidden by rotating the axes. The 36-source result alone with lower harmonics permits at most .01313 of the reference strength, equivalent to a pitch at most .01313 Planck lengths **in this linear model**. These are incompatibilities with published limit boxes. They are neither standard deviations nor joint confidence levels. Table I is vulnerable to angle wrapping outside its local spectral analysis. Table II depends on the polarization spectrum and filter. A very large angle cannot be treated as an unwrapped fitted slope without checking visibility.

**Independent conversion check.** In the usual complex harmonics the mean square is $[k_{30}^2+2\sum_{m>0}|k_{3m}|^2]/(4\pi)$. Taking the seven marginal components of [2017 Table IV](https://arxiv.org/pdf/1701.00437#page=8) at their quoted limits gives RMS at most $1.20\times10^{-26}$ GeV⁻¹. The paper infers multiple coefficients together. We use inverse variance weights when emulating its Gaussian construction. Enlarging each reported 95% half-width by 1.487 for a two-sided .025 family budget in that working model leaves a ratio above 223,000. The [Friedman et al. 2020 Table IV](https://arxiv.org/pdf/2003.00647#page=14) marginal posterior box instead gives $2.35\times10^{-25}$ GeV⁻¹, still a factor about 17,000 below F. These are different analyses with different assumptions. Marginal posterior percentiles do not constitute a simultaneous exclusion. No likelihood is constructed from a limit alone.

**Sensitivity.** Under an ideal zero-centered Gaussian measurement model with errors $b_i/1.96$, a two-sided Bonferroni threshold for .025 across 36 is 3.392. Adding the 90th normal percentile gives a sufficient amplitude .0313 of F even with lower harmonics free. The 27-source counterpart is about $3.04\times10^{-5}$. These are prospective sensitivities. The two reductions are diagnostics within the same optical family. They are not two independent discovery tests.

## Can spectral structure hide the many turns?

Exploratory robustness check. Write $u=E^2$ in eV² and f(u) for the complex polarized density before propagation, including instrument throughput, divided by total detected intensity. Extend it by zero. The observed linear fraction is

$$P=\left|\int f(u)e^{2i10^{-18} L\gamma u}du\right|
\le\frac{\mathrm{TV}(f)}{2\,10^{-18}L|\gamma|}.$$

The inequality integrates by parts in the bounded-variation sense and includes endpoint jumps. It is vacuous at a node. For each Table II source use the reported polarization minus 3.197 times its uncertainty, a one-sided .025/36 Gaussian sensitivity convention. Replace $1/b_i$ in the singular-value test by $2\times10^{-18}L_iP_{i,\mathrm{low}}$. In any orientation at least one source needs variation of **25.47 per eV²** or more, or **4.22** with lower harmonics. This uses the printed 2017 cosmology. A flat comparison with matter fraction .315 gives 25.83 and 4.30. A constant fully polarized density over a squared-energy width W has variation $2/W$. Narrow lines and strongly varying source angles can evade this test. The data list does not certify a uniform upper bound on variation. These comparisons account for wrapping without demanding an absolutely constant incident angle. They remain conditional on the measurement uncertainties, foregrounds and spectral assumptions. Selection on polarization and non-Gaussian degree errors prevent automatic coverage.

In fact choosing $f_i(u)=p_i w_i(u)\exp(-2i10^{-18}L_i\gamma_i u)$ with normalized intensity density $w_i$ reproduces **any** desired fraction $p_i$ exactly. This rival costs an independently tailored source spectrum per direction. Propagation cannot be inferred against that unrestricted rival from band-integrated measurements.

## High energy cross-check

[GRB 110721A](burst.md) is a separate, filter-dependent comparison. Under the stated model the maximum-splitting direction gives a visibility bound $2.68\times10^{-14}$ versus the reported .35 two-sigma floor. The node permits full visibility. The source distance is estimated. It cannot determine the preferred orientation. [Recent energy-resolved GRB work](https://arxiv.org/abs/2503.18277) provides context for the high sensitivity of polarimetry. Its scalar bounds cannot be applied unchanged to every direction. No empirical advantage for emergence follows.
