# Transfer one acceleration spectrum to a cantilever

[Design](extension.md) · [Independent calculation](mechanics.py) · [Enclosures](mechanics.log)

**If an additional white process exhausted the adopted LISA Pathfinder allowance**, the cantilever would acquire **108 to 901 µK** under mass-proportional CSL at 100 nm and **0.116 µK** under independent kicks at the same momentum width. Any smaller assigned fraction of acceleration **power** multiplies both predictions by that fraction. There is no detected signal to normalize this way. The chosen cantilever limit of 2500 µK cannot distinguish these possibilities. The transfer is a conditional benchmark for future experiments.

## Two noise budgets and one normalization

Use SI units, $m_0=1$ u, $r=100$ nm, and $D$ defined by $\langle F(t)F(t')\rangle=D\delta(t-t')$ along one axis. Thus $S_F=2D$ one-sided per Hz. The comparison assumes additive, stationary, temporally white noise independent of technical noise and ordinary dissipation, with a common law from mHz to kHz. Suppressed high frequencies, feedback or material-dependent rates change the extrapolation. Numerical enclosures below use nominal inputs, without propagation of apparatus uncertainties.

* [LISA Pathfinder 2016](https://ntrs.nasa.gov/citations/20170003535) measured a differential acceleration amplitude of $5.2\pm0.1$ fm s⁻²/√Hz from .7 to 20 mHz. [Armano et al. 2018](https://doi.org/10.1103/PhysRevLett.120.061101) reported $1.74\pm.05$ above 2 mHz. Use 1.84, the later value plus two quoted errors, as a generous engineering allowance. This does **not** establish 95% coverage for a new stochastic signal. Assign all of this power to the tested process, with no subtraction of measured technical noise. Use the [Helou et al. Table I](https://arxiv.org/pdf/1606.03637) nominal Au–Pt cubes, M=1.928 kg each, side b=46 mm, density 19881 kg/m³ and centers about 38 cm apart. For two equal uncorrelated forces, $S_a=4D/M^2$. The per-cube limit is $3.14623\times10^{-30}$ N² s. Inter-cube CSL correlations at 100 nm are negligible. The DP estimate below bounds their effect separately.
* [Vinante et al. 2016](https://doi.org/10.1103/PhysRevLett.116.090402), [eq. 7, Fig. 2 and supplement](https://arxiv.org/pdf/1510.05791), used a 3084 Hz fundamental mode with Q=38000. The fixed-slope thermal intercept was $0.28\pm1.18$ mK above 25 mK bath temperature. Their Feldman–Cousins upper limit on additive heating is 2.5 mK at 95% confidence. For a white mode force, $\Delta T=DQ/(2k_B m\omega_0)$ with $\omega_0=2\pi f_0$. The effective tip mass m comprises the rigid sphere (radius 2.25 µm, density 7430 kg/m³) and .236 of the 100 × 5 × .10 µm silicon beam (2330 kg/m³). This gives $m=3.82001\times10^{-13}$ kg and $D_{\max}=1.34471\times10^{-38}$ N² s. For CSL the step-mode cuboid has length .236 × 100 µm = 23.6 µm from eq. S.2. The preprint line after S.6 lists 2.36 µm, inconsistent with that product. We use the product and state the approximation. These are conditional recasts of a thermal intercept, not a new apparatus fit. [Multilayer sensors](https://arxiv.org/abs/2002.09782) can give stronger CSL limits and require another geometry.

## Independent and spatially coherent forces

An independent Poisson kick at rate η per nucleon has single-axis variance $\hbar^2/(2r^2)$. Thus $D_{\rm ind}=\eta(m/m_0)\hbar^2/(2r^2)$, projecting onto a mode with $m=\sum_j m_j A_j^2$ and signed displacement weights $A_j$. The projected mode receives only a share of the microscopic kinetic heating. We approximate nucleon number by mass in u and assume uncorrelated kicks also inside bound matter.

For mass-proportional CSL, [Vinante eqs. S.3, S.8, S.9](https://arxiv.org/pdf/1510.05791) give
$$
D=\frac{\lambda\hbar^2 r^3}{\pi^{3/2}m_0^2}\int d^3k\ k_z^2 e^{-r^2k^2}|\widetilde{\rho A}(k)|^2.
$$
Use their sphere and cuboid integrals. For the hybrid, unknown mixed terms are bounded in this weighted norm by $ (\sqrt{D_s}-\sqrt{D_c})^2\le D\le(\sqrt{D_s}+\sqrt{D_c})^2$. Thus we use the lower sensitivity for the conservative rate ceiling. At the 2016 LPF central reading the exact cube formula gives $2.9640\times 10^{-8}$ s⁻¹, consistent with Helou's large-cube expression. The log includes both LPF central readings and the allowance.

|Rate ceiling in s⁻¹|LPF at 1.84|Cantilever heating limit|
|---|---:|---:|
|CSL λ|3.712 × 10⁻⁹|8.621 × 10⁻⁸|
|Independent η per nucleon|.004874|105.122|

At the registered rates of $10^{-16}$ s⁻¹ the LPF amplitudes are .0003020 and .0000002636 fm s⁻²/√Hz, respectively. The projected temperature increments are $2.90\times10^{-12}$ to $2.43\times10^{-11}$ K and $2.38\times10^{-21}$ K. No measured excess is attributed to either source.

## Gaussian DP without assuming the small-cutoff limit at 100 pm

Use the white [Diósi–Penrose convention](https://arxiv.org/abs/1405.2868) with Gaussian standard deviation R per spatial coordinate, smoothing each point nucleus. For projected force use
$$
D=G\hbar\int\frac{d^3k}{(2\pi)^3}\frac{4\pi k_z^2}{k^2}e^{-R^2k^2}
\left|\sum_j \mu_j A_j e^{ik\cdot x_j}\right|^2 .
$$
Here $\mu_j$ are nuclear masses. At small R, substituting the effective site mass $\rho a^3$ for a simple lattice of spacing $a=4$ Å reproduces Helou's 40.1 fm lower limit at 5.2 and gives 80.2 fm at 1.84. This effective site mass need not equal the actual ion mass. We avoid extrapolating the isolated-site formula to the benchmark R.

A coarse bound retains the nonlocal terms. For $m=\sum\mu_j A_j^2$, the diagonal part lies between $G\hbar m\mu_{\min}/(6\sqrt\pi R^3)$ and the same expression with $\mu_{\max}$. The off-site kernel is a component of the negative Hessian of $\mathrm{erf}(s/(2R))/s$ at separation s. Its absolute value is at most $2/s^3$. Indeed for the normalized Gaussian source of enclosed mass B(s) and density g(s), the two radial Hessian eigenvalues by type are $-B/s^3$ and $2B/s^3-4\pi g(s)$, with $0\le4\pi g(s)\le3B/s^3$.

Assume distinct centers separated by at least d=100 pm. In shell $2^j d\le s<2^{j+1}d$, disjoint balls of radius d/2 give at most $(2^{j+2}+1)^3\le125\cdot8^j$ neighbors. With $2|A_i A_j|\le A_i^2+A_j^2$, the total off-site magnitude is bounded by $250 N G\hbar m\mu_{\max}/d^3$ for N shells. Adopt N=34 for a pair within 1 m with weights ±1 and m=2M, comparing to twice the per-cube D allowance. For the cantilever use N=24 within 1 mm and the effective mass above. Assume masses at most 250 u, at least 180 u for ideal Au–Pt or 8 u for the specified cantilever materials. These are explicit packing assumptions, neglecting impurities, electrons, internal motion and nuclear structure.

At R=100 pm the resulting upper bounds on D are below $1.523\times10^{-5}$ of the LPF allowance and $4.981\times10^{-10}$ of the cantilever allowance. Comparing the diagonal lower bound less the off-site envelope to the measurements gives necessary $R\ge49.49$ fm for LPF and $R\ge.629$ fm for the cantilever in the point-nucleus model. The latter extrapolates inside a nucleus and has no reliable interpretation as an exclusion for resolved nuclear matter. The larger LPF limit remains conditional on the material assumptions. These bounds use no radiation data.

Both instruments supply background lengths, masses, temperature or an acceleration calibration and external clocks. A fundamental metric remains consistent. The physical discriminant is the mass and shape scaling of the projector at fixed frequency response. Neither instrument determines the sign of a cosmological vacuum term.
