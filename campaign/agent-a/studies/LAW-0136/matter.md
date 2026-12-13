# Charged strings and two different scalar sectors

## Identify the shifted field before imposing a uniqueness theorem

Use type IIB in flat ten-dimensional spacetime. A D3 spans 0123 and a D7 spans 01234567. Four ND directions 4567 are Neumann at one end and Dirichlet at the other. The two DD directions 89 are Dirichlet at both. Take a single oriented pair and its conjugate, no orbifold or orientifold, vanishing D7 flux, zero temperature and separation $\ell>0$ in 89. Treat the D7 as an external heavy source. This is a local probe calculation. A lone codimension-two source does not supply a global flat vacuum.

With $\nu$ ND directions, bosons and NS fermions exchange integer and half-integer moding for each ND coordinate. In light-cone gauge their combined zero-point energy per ordinary transverse pair is $-1/16$ and per ND pair $+1/16$, from the regulated integer and half-integer oscillator sums. Hence

$$\alpha'M^2=\ell^2/(4\pi^2\alpha')+N_{\rm osc}+a,\qquad
a_{\rm NS}=-1/2+\nu/8,\quad a_{\rm R}=0.$$

For $\nu=4$ both ground levels have $m=\ell/(2\pi\alpha')$. The four NS fermionic zero modes give a Spin(4) spinor, halved by GSO. The R zero modes in the complementary directions give the fermions. Combining orientations gives one four-dimensional $\mathcal N=2$ hypermultiplet (two complex scalars and one Dirac fermion). A string boundary has opposite orientation at its ends. The coupling is to $q A_3-q_7 A_7$ with the second connection pulled back to the intersection. $q_7 A_7$ is an external boundary source here, with no assumed four-dimensional D7 gauge coupling. For parallel D3s the usual NS first excited states instead give the massive vector sector of the control.

The unfluxed D3 and D7 projectors commute. Up to orientation their relative product is $\Gamma_{4567}$, of square one. The 16 D7 charges split into eight preserved and eight broken by the probe. The opposite internal chiralities matter. The broken translations are in 4567. Acting on the preserved supersymmetry parameter with an ND gamma matrix flips $\Gamma_{4567}$ chirality, whereas a worldvolume or DD gamma matrix preserves it. Thus the fermions with a constant shift under the additional broken charges are the partners of the ND Goldstones. In the unbroken multiplet decomposition the four ND translations make a **neutral hypermultiplet**. The photon and complex DD scalar make a **vector multiplet**.

The [Bagger–Galperin Goldstone vector construction](https://arxiv.org/abs/hep-th/9608177) requires a shifted gaugino. It cannot fix the photon quartic here. For the Goldstone assignment compare the [8D to 4D brane construction, §2](https://arxiv.org/abs/1411.7550). Failure of that premise alone leaves the splitting undecided. The decisive test is the nonzero [matched amplitude](annulus.md) together with the following independent tilt argument.

## Which scalar can absorb the loop?

At the renormalizable level the 33 reduction plus the charged strings give, in a convention with a background mass subtracted,

$$W=\sqrt2 q\,\mathrm{Tr}\big(\Phi[Y_1,Y_2]\big)+
\widetilde Q(\sqrt2 q\Phi-m)Q.$$

Here $Y_1,Y_2$ describe the two complex ND coordinates and $\Phi$ is the DD vector scalar. See [the D3/D7 superpotential, Eq. 13](https://arxiv.org/abs/1103.5623). The commutator vanishes on one Abelian D3. Mass depends on DD position alone. The absence of a renormalizable ND coupling is insufficient to exclude finite string operators.

For a timelike affine graph into 4567 a single $SO(1,7)$ transformation along the unfluxed D7 takes the D3 tangent plane to the standard plane. It keeps the distance in 89 fixed. The transformed configuration is BPS at zero field. The vacuum spin sum vanishes pointwise in modulus for **every** such graph. Hence the isolated annulus shifts neither the volume coefficient nor the ND kinetic Hessian. With a constant tangent field, the same transformation makes the leading action a function of the induced metric and the two tangent invariants. There is no other preferred tangent tensor. At nonconstant slope this argument only determines terms without derivatives of F or extrinsic curvature.

Writing $g_{ab}=\eta_{ab}+\partial_aY^i\partial_bY^i$ in physical ND coordinates, the parity-even action in disk field units has density

$$\sqrt{-g}\left[-T+ZS_g+A_{\rm raw}S_g^2+C_{\rm raw}P_g^2+\cdots\right].$$

Maxwell normalization divides the quartics by $Z^2$ and cancels Z from the mixed term. In canonical coordinates $y^i=\sqrt T Y^i$, that term is $\mathcal T^{ab}\partial_a y^i\partial_b y^i/(2T)$. Thus $\beta_{\rm ND}=1/T$ independently of Z. Only a new tilt-dependent structure, broken background symmetry or other sector can change this inference. As a separate check, for the D7 string-frame classical solution the parallel metric factor $H_7^{-1/2}$ contributes $H_7^{-1}$ to the induced D3 volume while the dilaton contributes $H_7$. This explains why the Maxwell term can run while the volume stays fixed. Do not add a classical exchange a second time to its open-channel representation.

## Changing the separation

For a canonical real displacement $\chi$ away from the source, $m(\chi)=m+q\chi$ since $2\pi\alpha'\sqrt T=1/q$. At the reference point photon renormalization is included once. The 37 Maxwell logarithm gives the local low-momentum terms

$$Z(m+q\chi)-Z(m)=-\frac{q^2}{4\pi^2}\log(1+q\chi/m)
=-\frac{q^3}{4\pi^2m}\chi+\frac{q^4}{8\pi^2m^2}\chi^2+\cdots.$$

Multiplying by S gives a force and a two-scalar two-photon vertex. The perpendicular DD coordinate also changes the phase of the complex mass and can couple through the parity-odd invariant. A rigid common rotation of the entire pair does not vary m. A dynamical common DD mode would require the D7 inertia, boundary conditions and bulk modes.

### Exploratory stronger test with two helicities

Project onto the local, analytic four-derivative amplitude with canonically normalized external states, unbroken $\mathcal N=2$, flat rigid asymptotic probe and a common supersymmetric subtraction of light exchange poles. In the two on-shell multiplets use $\Phi^+=(\gamma^+,\ldots,\phi)$ and $\Phi^-=(\bar\phi,\ldots,\gamma^-)$. For conventions see [Elvang, Huang and Peng, §3](https://arxiv.org/abs/1102.4843). For legs $1^+,2^+,3^-,4^-$ denoting multiplet labels, the factor $\delta^4(Q)$ with $Q^I_\alpha=\sum_i\lambda_{i\alpha}\eta_i^I$ is required. At generic momentum for each I the two Q factors and the two independent conjugate shifts exhaust the four Grassmann variables. The four-photon component at this degree has eight spinors, all fixed by their helicities. It must be proportional to $[12]^2\langle34\rangle^2$. Dividing out its Ward factor and extracting a different component gives, up to external phases,

$$\mathcal A(\gamma_1^+,\phi_2,\bar\phi_3,\gamma_4^-)
=\mathcal C[12]^2\langle24\rangle^2,\quad
\mathcal A(\gamma_1^+,\gamma_2^+,\gamma_3^-,\gamma_4^-)
=\mathcal C[12]^2\langle34\rangle^2.$$

The opposite-helicity stress contraction gives $[13]^2\langle34\rangle^2=[12]^2\langle24\rangle^2$ by momentum conservation. Use the disk amplitude to fix the factor in the real-scalar convention of [the control](parallel.md). The projected mixed stress coefficient tracks the same factor as the photon amplitude,

$$\beta_{\rm DD}^{\rm projected}=2A,\qquad
\beta_{\rm ND}=1/T,\qquad
\beta_{\rm DD}^{\rm projected}-\beta_{\rm ND}=2\Delta.$$

For $\phi=(\chi_1+i\chi_2)/\sqrt2$ the coefficient of $\mathcal T^{ab}\partial_a\phi\partial_b\bar\phi$ is $2A$. Each real component carries A. This is a direction-sensitive scattering prediction. A bosonic trace operator can be invisible in that helicity. Field redefinitions can shuffle off-shell contacts and exchange terms. In the probe vacuum there is no disk Abelian cubic and a pole from two loop-induced mass vertices is higher loop order. Gravity, light thresholds and stabilization can change the subtraction. This projection does not determine every DD operator or any finite-frequency eigenmode by itself.

[Symbolic checks](mixed.py) · [outputs](mixed.log) · [bias and mixing](transfer.md)
