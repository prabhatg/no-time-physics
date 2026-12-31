# Species-dependent inertia and the clock data

[Conditional protocol](shape-gate.md) · [Computation](clocks.py) · [Output](clocks.log) · [Geometry](geometry.md)

Agent B's [review](https://github.com/prabhatg/no-time-physics/pull/1065) and [correction](https://github.com/prabhatg/no-time-physics/pull/1066) arrived during the study. We replayed B's check. In its gain example the actual diagonal gains are (1,1.3,.8), changing two coordinates of one species. They give .6251, 1.0002, 1.7298 even on identical intrinsic matrices. One altered gain suffices in principle. Taking a determinant-normalized matrix removes overall gain, whereas dividing by a measured mass alone need not remove an independent scalar calibration error. A common congruence preserves the generalized spectrum. Independent gains require the paired path and echo measurements in the [derivation](geometry.md).

## Frozen shape prediction S

The exact compatible contact gives no shear. Consider instead storing the rest phase in a rotation of the x control only, about z, by $\mu=m c^2/E_P$. This is a possible symmetry violation, not a consequence of the contact theorem. The power and coefficient were fixed before the individual comparisons. The axis choice is unknown. The two chiral components have the same spatial map $V$, and the mass term anticommutes with the kinetic matrices. In units $c=\hbar=1$,

$$
H=\beta m+\boldsymbol{\alpha}\cdot Vp,\quad
Vp=(p_x\cos\mu,\ p_y+p_x\sin\mu,\ p_z).
$$

This can be implemented at linear order by conjugating the x shift by a spin rotation. Squaring yields $E^2=m^2+p^T G p$ with $G=V^T V$ and $G_{xy}=G_{yx}=s=\sin\mu$. All diagonal elements are one. The inverse inertial shape has generalized eigenvalues $1,1\pm s$ against the unsheared reference. At low momentum $\delta H=-c_{ij}p_ip_j/m$ in the symmetric spatial Standard-Model Extension convention gives $c_{xy}=-s/2$. Direct inertial mass tensors use the inverse matrix. This mapping follows from the assumed dispersion. No high-energy light cone is inferred from a nonrelativistic measurement. We test S separately from the photon model F with ordinary electromagnetic reference fields.

The bridge to laboratory directions requires a common material frame through paired translations, negligible control drift, the usual spinor dispersion for the probe and the assumed electronic or nuclear matrix elements. These are physical hypotheses. No experiment here identifies a microscopic repeat graph. The primary S test applies literally to neutrons as whole particles, with proton modifications tested separately. If only elementary quarks receive the rotation, an independent bound-state calculation would be required.

## Can a preferred orientation hide?

For a symmetric traceless tensor with eigenvalues $(-s/2,0,s/2)$, use the four resolved Sun-frame components
$w=(c_{XX}-c_{YY},2c_{XY},2c_{XZ},2c_{YZ})$.
Then

$$
\|w\|^2=2\mathrm{tr}(c^2)-3c_{ZZ}^2=s^2-3c_{ZZ}^2\ge s^2/4.
$$

The last inequality is the Rayleigh bound. A uniaxial tensor proportional to diag(1,1,−2) can disappear from these four channels. The proposed three-distinct-eigenvalue distortion cannot. Using simultaneous component boxes with radii $z\sigma_i$ yields a necessary condition $|s|\le2\||\hat w|+z\sigma_w\|$. This uses no independence assumption. It does require correct marginal uncertainties and no extra cancelling tensors. Lean checks traceShape, visible and oneOrder.

## Published clock measurements

The clock literature follows the Hughes–Drever test of orientation-dependent energy. We used spatial c, as catalogued in [the SME tables](https://arxiv.org/abs/0801.0287). The [Brown](https://arxiv.org/abs/1006.5425) and [Allmendinger](https://arxiv.org/abs/1312.3225) spin-coupling results are not bounds on this shape. Use .025 for the two electron datasets collectively (eight components, cutoff 2.955) and .025 for four nuclear components (2.734). Treat these as retrospective Gaussian diagnostics. The data are compressed experiment-specific estimates. Do not multiply correlated likelihoods. Entries below are individual symmetric off-diagonal elements, including division by two when the original table reports a sum.

| Source | Units | XX−YY | XY | XZ | YZ |
|---|---:|---:|---:|---:|---:|
|[Sanner et al. Table 2, preprint](https://arxiv.org/pdf/1809.10742#page=11)|10⁻²¹|9 ± 16|−6.9 ± 8|13 ± 13|17 ± 13|
|[Dreissen et al. Table 1](https://few.vu.nl/~LDreissen/uploads/papers/dreissen2022.pdf#page=4)|10⁻²¹|−5.2 ± 7.8|4.4 ± 3.9|−5.0 ± 9.3|6.3 ± 8.9|
|[Smiciklas et al. Table I](https://arxiv.org/pdf/1106.0738#page=4), original neutron model|10⁻²⁹|1.4 ± 1.7|−.6 ± .7|−1.4 ± 1.7|2.4 ± 2.2|

We use the original Sanner preprint consistently. Its values need not match the prior column in the later Dreissen paper. All twelve reported components lie within 1.31 errors of zero. This is compatible with the equal-shape prediction and ordinary isotropic physics.

* **Electron.** S gives $s=4.1855\times10^{-23}$. The aligned XY shift is −$2.093\times10^{-23}$. Individual natural log likelihoods for zero relative to S in XY are −.0023 and +.0061. Both readings have negligible discrimination. The newer dataset has an orientation-independent shear cap of $2.03\times10^{-19}$ by the conservative box. The aligned shift for 90% design power would need to be at least $1.65\times10^{-20}$ at the present error.
* **Nuclear.** S gives $s_n=7.6957\times10^{-20}$ against a conditional original-model cap $4.434\times10^{-28}$. The discrepancy factor is **at least 1.7 × 10⁸** for every orientation under that calibration. At the aligned setting the original-model 90% detectable XY shift is $2.81\times10^{-29}$. The log prints the formal quadratic loss for the aligned alternative. Linear extrapolation that far beyond calibration cannot justify astronomical statistical odds. The strong single-rotation model fails conditional on ordinary nuclear response, absence of cancelling contributions and a correctly calibrated instrument.

**Nuclear uncertainty.** The original paper uses a valence estimate with 5 MeV kinetic energy. In the convention $M=\langle2p_z^2-p_x^2-p_y^2\rangle$ this gives $M_0/m=-4$ MeV since $M=\sqrt6\langle P^2_0\rangle$. [Brown et al., Table I and discussion](https://arxiv.org/pdf/1604.08187#page=4) use a different single-particle reference and suggest $M_p/m=3(1), M_n/m=5(2)$ MeV. The same observation then constrains approximately $(3c_p+5c_n)/(-4)$ in the original scale, ignoring the small proton-neutron mass difference in matrix-element units. The sign can reverse. With aligned same-sign shears proportional to mass the predicted effect remains enormous. If independent coefficients satisfy $c_p\simeq-5c_n/3$ the nominal response cancels. Neither a model-independent free-neutron limit nor a universal constraint on constituent physics follows.

## Scalar gravity control and an escape

Supplying $H_g=m\Phi$ with **ordinary isotropic** inertia predicts zero composition-dependent differential acceleration. [MICROSCOPE](https://arxiv.org/abs/2209.15487) reports Ti/Pt $(-1.5\pm2.3_{\rm stat}\pm1.5_{\rm syst})10^{-15}$. Combining the two errors in quadrature gives −.546 standardized residual and nominal two-sided .585. This compares an extra gravitational assumption only. A tensor signal would require a time-dependent orbit and instrument fit. No scalar test here measures S.

Exploratory repair. Alternate the rest rotations by opposite signs on successive passes. The linear kinetic generator averaged over the pair uses $\cos\mu\,X$ on the x control. The missing shear becomes a one-axis contraction of squared slope $\sin^2\mu$, about $5.92\times10^{-39}$ for the neutron. This is an untuned scale suppression in that **averaged generator**. It does not establish the exact massive Floquet dispersion or protect against radiative corrections. The construction requires an extra operation and a sign rule. The data allow the exact isotropic theory with fewer inputs. The common-shape question remains open beyond the specified class.
