# Two tests of the proposed shared scale

[Decision record](gate.md) · [Predictions](phase.log) · [Measurement inputs and integration](atom.py) · [Scores](atom.log) · [Field calculation](stiff.md)

The first test uses the weak model. The second grants a speculative relativistic completion even after the weak model fails. They must not be combined into one likelihood. The numerical targets include previously used data, so the decision record fixes a retrospective analysis. It is not a blind preregistration.

## 1. A clock, inertia and the photon band

Use $A=4\pi\alpha$, $u=A^2K$, $c_\gamma=\sqrt{uK}=AK$. This **supplies** electromagnetic strength. In the harmonic regime with charge one, the static Coulomb tail is $-u/(4\pi R)$. For the dilute charge edge at fixed momentum, the leading dispersion along an axis is $2h\mathcal Z(1-\cos8p)$ above rest. Here h denotes energy hopping and $\mathcal Z$ the transverse transport overlap. In the following formulas $\hbar=1$. The kinetic mass is inverse curvature. Thus

$$
E_0 E''(0)=64 M^2 r^8\mathcal Z/d^7,\qquad
\eta=\frac{m_{\rm kin}c_\gamma^2}{E_0}=\frac{(AC)^2d^7}{64\mathcal Z},\qquad
\frac{c_{\rm curvature}}{c_\gamma}=\eta^{-1/2}.
$$

This is a comparison of low-momentum coefficients in a joint weak-hopping, large-volume limit. The maximum **axial group velocity** in the leading matter band is just $16h\mathcal Z$. A high-energy limiting speed cannot be inferred from the curvature, and [collider bounds](https://arxiv.org/abs/0809.3217) on postulated relativistic dispersions cannot be applied directly.

The frozen flat-link result is .46414. The [photon audit](stiff.md) fixes holonomy, removes the photon zero mode, supplies uniform compensation, and shows that the leading hopping is nonzero even with the positive local stiffness perturbation. It specifies the momentum window for finite differences. A freely integrated holonomy can give exactly zero twist response even with mobile charges. At L=256 the uniform overlap is .904795. A charge changes local plaquette stiffness by a factor 1.029142 near its position. Including the displaced vacuum bounds the coefficient ratio η between .51224 and .51314 at that volume.

For the infinite-volume estimate in [phase.py](phase.py), integrate the axial string factor $|\sum_{j=0}^7e^{i\pi j x}|^2$ exactly per x bin over the positive unit octant. Put $X=4\sin^2(\pi x/2)$ and $Y=4\sin^2(\pi y/2)+4\sin^2(\pi z/2)$. The remaining integrand $Y/(X+Y)^{3/2}$ decreases with X and peaks at $Y=2X$ for positive X. In the origin cell its upper mean is $n\log(1+\sqrt2)$ from $1/(2\sqrt{y^2+z^2})$ on a square of side 1/n. At 256 bins per axis the resulting lower and upper sums give 4.33078–4.39938. With the defect bounds the estimated leading η lies in **.51185–.51356**. Endpoints are rounded out, using ordinary floating point. Even the looser .53 ceiling fails. The soft-mode remainder has no calibrated finite-r error. The harmonic assumption neglects compact nonlinearities at fixed A≈.0917. The static loop bound in [model.md](model.md) does not control these. A frequency-dependent electric response from gapped oscillators has a perturbative coefficient of order $r^2/M$ at fixed on-site spectrum, versus bare $1/u$ of order $1/(Mr^4)$. Additional modes or nonperturbative corrections could change this hierarchy.

**Measurements.** For this paragraph h is Planck's constant. Carry forward [the mass data and recoil derivation](../LAW-0507/clock.md). The [rubidium recoil](https://doi.org/10.1038/s41586-020-2964-7) $b=4.59135925890(65)\times10^{-9}$ m²/s, mass ratio $86.9091805291/.000548579909067$ and observed c give $hc^2/[b(A_{\rm Rb}/A_e)]=510998.951$ eV. [Annihilation in ice](https://doi.org/10.1143/JPSJ.53.4125) gives $E_{\rm ann}=511003.1\pm3.2$ eV including the binding correction. The ratio is **.999991881 ± .000006262**. Conventional low-speed recoil, transferable mass and detector calibrations, and equality between the per-particle annihilation energy and the rest gap are assumptions. The transformed curvature ratio is 1.0000041 ± .0000031 versus about 1.396. These are the same comparison. The leading [positronium](https://doi.org/10.1103/PhysRevLett.70.1397) check $h\nu_{1S,2S}/[(3\alpha^2/16)E_{\rm ann}]=.99992418$ shares the denominator and omits known spectroscopic corrections. A continuum Coulomb pair would predict η to leading order because the binding uses kinetic mass. In the lattice model that continuum assumption fails.

| r | Max photon energy / rest gap, leading | Axial group speed / photon speed | Would-be equal-mass Bohr radius in eight-link strides, granting η=1 |
|---:|---:|---:|---:|
| .010 | .000001034 | .0000000727 | .0000102 |
| .025 | .00004037 | .00000284 | .000399 |
| .050 | .0006460 | .0000454 | .00639 |

The harmonic band ends at $2\sqrt3 c_\gamma$. Even the most favorable endpoint gives only 330 eV for the electron rest calibration. The 5.10 eV optical interval fits inside the band except at .010. At all three points the band cannot carry two-photon annihilation, and $2c_\gamma/(\alpha E_0)$ is far shorter than the stride. Dividing that inferred radius by the actual η also fails by orders of magnitude. These are failures of the identification before any precision atomic interpretation.

**A conditional clock.** Prepare a resonant superposition of one reference excitation and one signal excitation at fixed total energy. A reference phase projection on $(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2$ gives relative phase θ up to orientation. To read several periods or frequencies one needs a larger reference. For example, use a clock with complementary levels $E_*-E_i$ for signal levels $E_i$, a stationary sum of matched pairs, and covariant reference states with coefficients $\exp[-i(E_*-E_i)\tau]$. Conditioning yields signal coefficients proportional to $\exp(-iE_i\tau)$. A finite clock uses a normalized phase measurement or a finite observation window, with ambiguities on recurrence. The resonant spectrum, preparation and readout are supplied. An isolated energy eigenstate gives no tick. This protocol predicts ratios of phases conditional on reference readings. It supplies no order of readings, unique causal arrow or autonomous phase reference.

With .025 and L=64, counterpropagating photon pairs relative to an ideal rest-pair scale $2tM$ have leading ratios $1.143705\,10^{-6}$ and $2.284655\,10^{-6}$ for axial modes 1 and 2. No second frequency fit. Use dilute, separately compensated matter or subtract its mutual interaction. A physical clock that can count cycles, prepare this spectrum and read it nondestructively has not been derived.

## Distance independently of phase rate

Calibrate the field work on an externally pinned unit charge pair, subtract local core terms and normalize by u. The measured difference is $G(0)-G(R)$, inverse cubic Laplacian with zero mode removed. The field measures one link if probes are independently placed. A mobile bright charge in a fixed tag can change its position by eight links. At L=32,64,128 the eight-link work is .242387, .242701, .242738. The ratios of sixteen-link to eight-link work are 1.01452, 1.02008, 1.02057. Work saturates. Its subtracted tail gives an inverse-distance scale. A reader restricted to the moving charge samples an aliased graph and cannot infer the one-link Green function from those observations alone. Duplicate the system with twice the pitch and the same dimensionless parameters. These readings agree while the two spans differ.

An exploratory rescue sets t≈.420319 to give η=1 with fixed uniform L=256 overlap. Local stiffness changes with t, so this is only a sensitivity fit. Even granting exact matching at zero momentum, the ratio of squared matter energy increment $E(p)^2-E_0^2$ to photon energy squared is, to leading order,

$$
Q(p)=\frac{\sin^2(4p)}{64\sin^2(p/2)}.
$$

The normalized quartic coefficients differ by a factor 64. At L=64, $Q_1=.95040$ and $Q_2=.81318$. At L=32 they are .81318 and .41053. The same-pitch nearest-neighbor rival has Q=1. With one shared calibration at the first nonzero mode the ratio of the two Q values on L=64 is .85561 (approximately), while the rival gives 1. This can be measured with independent spatial preparation, two quadratures and a phase reference. Reject the equal-shape rival for a reproducible two-sided deviation exceeding 3.0781 combined SE. Resolve a .144 difference with SE below .033 for 90% design power. Calibration, Fourier resolution, finite lifetime, missing excitations, orientation and momentum-window errors must enter that SE. A zero signal cannot certify the delay. At .025 the leading bandwidth is extremely small. A finite-size simulator can start at larger hopping only with an independently checked finite-r prediction. No such data were scored here.

## 2. A measured length-sensitive probe of the extra copies

Give a different rival every opportunity to succeed. Grant matched Lorentz cones and a continuum with one minimally coupled complex scalar of electron mass and charge per translated bright tag. Keep ordinary muon and proton dynamics. Ask whether the spatial electric response can agree with muonic hydrogen. This is a replacement test of the electron loop. It does not extrapolate the failed lattice band. It is independent of any argument based on electron spin. If the copies have different thresholds, form factors, confinement or weak production the test changes.

Let $a^{-1}=\alpha m_\mu m_p/(m_\mu+m_p)=.692989$ MeV with $m_\mu=105.6583755$, $m_p=938.272088$ MeV and $\alpha^{-1}=137.035999206$ as in the earlier comparison. In the static, first-order response the positive spectral integral adds to $2P-2S$ by

$$
\Delta=\frac{\alpha^2}{3\pi}\int_{4m^2}^\infty\frac{ds}{s}R(s)
\frac{x^2}{2a(1+x)^4},\quad x=a\sqrt s .
$$

Integrate $e^{-\sqrt s R}/R$ against the normalized hydrogenic 2S minus 2P radial densities to get the last factor. In point scalar QED the current matrix element is proportional to the relative four-momentum. The angular integral of the scalar $\sin^2\theta$ distribution with two-body phase space gives $R_S=\beta^3/4$ in units of the massless Dirac cross section. The fermion control is $R_D=\beta(1+2m^2/s)$, $\beta=\sqrt{1-4m^2/s}$. Real pairs of a fixed tag carry zero net tag charge. Tag conservation does not remove this term. In a continuum effective action this calculation counts only the surviving infrared fields after matching α at zero momentum. Adding the full loop again to a photon action already integrated through these scales would double count it.

[Ordinary QED, Table I](https://arxiv.org/abs/1208.2637) gives 205.0074 meV for the leading electron polarization. The calculation reproduces **205.00738**. One scalar gives 32.15875 meV. Restricting to $2m\le\sqrt s\le4m$ gives **10.03811 meV** per scalar. Using the annihilation calibration in place of the recoil mass gives 10.03805. Even the narrower range $2.6m$ to $3.6m$ gives 6.07406. A simple lower sum on that narrower range uses the minimum β and the minimum radial weight at opposite ends, giving 3.28290 meV.

| Scalar copies | Full leading term, meV | First threshold interval only, meV | Maximum fraction of that interval allowed by 230 meV |
|---:|---:|---:|---:|
| 128 | 4116 | 1285 | 17.90% |
| 256 | 8233 | 2570 | 8.95% |
| 512 | 16465 | 5140 | 4.48% |

The [measured interval](https://doi.org/10.1146/annurev-nucl-101920-024709) is **202.3706(23) meV**. Use the explicit [reference formula](https://arxiv.org/abs/1208.2637) $206.0336(15)-5.2275(10)R_p^2+.0332(20)$ meV, with R in fm, as a transparent historical calibration. For developments see [the modern review](https://doi.org/10.1103/RevModPhys.96.015001). The [2026 electronic hydrogen result](https://doi.org/10.1038/s41586-026-10124-3) supplies .8406(15) fm under standard theory. It does not use this muonic line as the fitted radius here. The reconstructed QED benchmark is 202.3730 ± .0136 meV including measurement error in quadrature, a residual of −.18 SE. Subtracting the calculated Dirac term leaves −2.6344 meV. Changing the electronic vacuum response would also change the calibration of this radius, radiative corrections and possibly the reduction of measured transitions. This is a conditional benchmark with neglected covariance.

For a broader stress test allow all residual contributions down to −27 meV and a measured total up to 203 meV, hence 230 meV for positive spectral response. These are chosen envelopes. Varying the radius alone over 0–1 fm stays well inside them. Even the lower sum 3.28290 times 128 exceeds 230. With strong interactions the free-scalar spectral normalization need not hold. If the **actual positive contribution** on the first threshold interval retains a fraction f of the tabulated value and the residual budget holds, the last column bounds f without any assumption about dominance of the first loop at higher energy. Large multiplicity compromises perturbation theory, and this bound cannot exclude arbitrary interacting completions or prove a lower bound on f from charge alone.

## Statistical interpretation

Use the recorded family allocation .025 over twelve two-sided comparisons, critical normal deviate 3.07809, design separation 4.35964 SE for at least 90% power. For fixed-mean Gaussian models with equal error, $\log(L_1/L_0)=[(y-\mu_0)^2-(y-\mu_1)^2]/(2\sigma^2)$. The [scores](atom.log) use the conventional mean as null. At η=.53 versus 1, even a .01 absolute uncertainty gives log ratio −1104 and power effectively one. The charge-eight and earlier rotor alternatives do worse. A model allowed to fit η exactly gains only about .84 log unit over unity at the stated experimental error. It spends one parameter and still lacks the measured photon band. The speed transformation is only a coordinate check.

For the 128-copy threshold term alone with the same residual as QED and 100 meV hypothetical error, the log ratio is −58.31. Even retaining half the threshold term gives −9.57 and power .903. The 100 meV and half-strength choices are exploratory stresses. Neither this Gaussian model nor the much larger measurement-only discrepancies include a controlled error on the proposed theory. They quantify the size of the mismatch. Exact algebraic gates have no sampling power. A general theory with independent fitted response functions, or a timed Hamiltonian with the identical records, has no specified different likelihood. There is **no likelihood advantage for emergent time or distance**.
