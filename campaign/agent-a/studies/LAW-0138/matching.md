# Gravity and matter in the same effective action

## A compact reference and a distinction between modes

Use the [LAW-0137 orientifold limit](../LAW-0137/gravity.md) of F-theory on elliptic K3 times K3. Four physical D7s sit on each of four negative O7 planes. Set flux and dissolved D3 charge to zero. The curvature charge is $\chi/24=24$, so require 24 physical D3s including our probe. Put the other 23 away from it, counting quotient branes once. This is a supersymmetric charge assignment with mobile moduli. It supplies neither a solution for every warp factor nor stabilized scalar masses. We use flat four-dimensional vacuum asymptotics locally on the incoming side of a wave.

In a ten-dimensional Einstein-frame patch use $ds_{10}^2=e^{2W+2\Omega}g_4+e^{-2W}\tilde g_6$, at fixed bulk moduli. Factoring the determinant and the inverse four-metric from the Einstein term gives

$$M^2=e^{2\Omega}\int d^6y\,\sqrt{\tilde g}\ e^{-4W}/\kappa_{10}^2.$$

The minimal constant bulk scalar mode uses the same warped volume, after its own ten-dimensional kinetic prefactor. A D3 position is **localized**. Expanding its pullback gives stiffness $T_3e^{4W_0+4\Omega}$ but displacement kinetic metric $T_3e^{2\Omega}\tilde g_{ij}(Y_0)$. Its Maxwell term loses the metric conformal factor. A static fundamental string at constant dilaton has $m=T_F^E e^\Omega\int_{\rm path} d\tilde s$, from the product of the time and internal metric components. The local warp cancels there too. A path survey must separately fix the internal length and the frame. A varying dilaton, compensators and mixing with mobile branes change these maps. See [Giddings and Maharana, Eq. 3.28](https://arxiv.org/abs/hep-th/0507158) and [Martucci, §6](https://arxiv.org/abs/1411.2623).

In the constant $\Omega=0$ convention the transverse tensor operator is $-\tilde\Delta\psi_n=m_n^2 w\psi_n$ with $w=e^{-4W}$ and $\int\sqrt{\tilde g}w\psi_n\psi_l=\delta_{nl}$, as follows by transforming [the warped mode equation, Eq. 22](https://arxiv.org/abs/0802.2958). With normalized source profiles and the constant mode removed, the kernel of $-\tilde\Delta$ inverts $\delta_{\tilde g}(y,Y)-w(y)/\int w\,d\tilde V$. Accordingly the on-axis four-dimensional zero mode carries the universal transverse quadratic focusing. The internal Green function supplies additional localized terms. At coincident points it needs a regulator. Below a gap define a finite matching matrix

$$k_{ij}=\sum_{n>0}g_{ni}g_{nj}/m_n^2$$

with $g_{ni}$ the canonical couplings to the two smeared sources. It is a Gram matrix. Thus $k_{12}^2\le k_{11}k_{22}$, while either cross sign is possible. A light tower cannot be eliminated this way.

## What an on-shell measurement fixes

Use signature $(-+++)$, $S=-F^2/4$, $P=\mathbf E\cdot\mathbf B$, $T^{ab}=F^{ac}F^b{}_c+g^{ab}S$, $Y^i_{ab}=\partial_a\phi_i\partial_b\phi_i$. The retained density divided by $\sqrt{-g}$ is

$$\mathcal L=M^2 R/2+S-\tfrac12\sum_i\mathrm{tr}Y_i+
 A S^2+C P^2+\sum_i[B_i T:Y_i+D_i S\,\mathrm{tr}Y_i]+\ldots.$$

B is **half** the previous $\beta$ and has mass dimension −4 like A. Include the parity-even, constant-coefficient curvature sector

$$a_R R^2+b_R R_{ab}R^{ab}+c R_{ab}T^{ab}+d R S+
\sum_i(\eta_i R_{ab}Y_i^{ab}+\zeta_i R\,\mathrm{tr}Y_i)+e\,C_{abcd}F^{ab}F^{cd}.$$

Here C with indices is the Weyl tensor. This covers the curvature operators relevant to the indicated ports through four derivatives, with shift-symmetric diagonal spectator scalars. In four dimensions a constant Euler density removes the other curvature square. The Riemann contraction with FF equals Weyl FF plus $2\,\mathrm{Ric}:T-2RS/3$. Integration by parts, Bianchi identities and leading equations remove redundant photon divergences and scalar boxes in the neutral source-free patch. Scalar self-interactions, parity violation, light charges and variable couplings require additional terms. Compare [Davies and Reall, §1](https://arxiv.org/abs/2112.05603).

To first order in these operators, $\mathrm{Ric}=(T+\sum_iY_i)/M^2$ and $T:T=4(S^2+P^2)$. Keeping induced contacts and using canonical external legs gives

$$\widehat A=A+4c/M^2+4b_R/M^4,\quad
\widehat C=C+4c/M^2+4b_R/M^4,$$
$$\widehat B_i=B_i+(c+\eta_i)/M^2+2b_R/M^4,\quad
\widehat D_i=D_i+d/M^2.$$

The other terms include scalar self-couplings and contacts with any additional source stress. The hats are invariant under a consistent change of field variables. Varying one bare term while holding the others fixed is a different theory. No measurement can determine a purely redundant c separately. Under a physical c-only change, $\widehat A-4\widehat B_i$ stays fixed. A separate mixed measurement fixes the remaining **reduced** direction. The following argument uses hats implicitly.

| External legs | Leading result after subtracting light exchange with its gauge completion |
|---|---|
| One graviton, two photons | Minimal vertex $h:T/2$ in metric perturbation units. The extra degree-four all-plus amplitude is proportional to $e[01]^2[02]^2/M$ and its conjugate. The unbroken highest-helicity Ward test of [LAW-0137](../LAW-0137/gravity.md) motivates e=0 in the unfluxed vacuum. |
| Two gravitons, two photons | An independent local polynomial needs at least 4+4+2+2 spinors, i.e. six momentum powers. At degree four only lower-vertex completions can contribute. The reduced analytic tree correction vanishes when e=0. This statement subtracts the entire gauge completion, not just its pole denominator. At degree six a Weyl-square times FF interaction survives. |
| Four photons | In a local polarization basis use the multilinear coefficient of $AS^2+CP^2$ on the sum of four external curvatures. Equivalently $2\sum_{(ij)(kl)}(A S_{ij}S_{kl}+C P_{ij}P_{kl})$, where each cross invariant is the bilinear term in the sum of two fields. |
| Two photons, two real scalars | The contact is $B_i T_{12}:(p_3p_4+p_4p_3)+2D_i S_{12}(p_3\cdot p_4)$ up to the common external derivative phase. The opposite-helicity projection isolates B. |

These are analytic low-energy amplitudes in a specified basis. Massless loop cuts, moduli exchange and the full compact string S-matrix are outside the computation.

## A useful cancellation

A gapped massive spin-two mode coupled to conserved stress contributes half the contracted squared source divided by its mass squared, with trace subtraction $-1/3$. The electromagnetic trace vanishes. For universal co-localization its local exchange shifts $(A,C,B_i)$ by $(2k,2k,k)$. Hence **$A-2B_i$ survives the entire universal tensor sum**, even though ordinary relative propagation $A-B_i$ changes. For different profiles the residual shift is $2(k_{\gamma\gamma}-k_{\gamma i})$. Independent Ricci and scalar terms can also move it. The tensor-only calculation is a bosonic matching test. Other members of a supersymmetric tower cannot automatically be dropped. Never add an exchange twice if already encoded in an open-string loop.

## Transfer from the earlier charged spectrum

Use the earlier local flat result as a conditional matching input. For the ND displacement along the D7 take $B=1/(2T)$ and $A=C=B+\alpha^2 F(r)/m^4$, with $F$ from [the orientifold trace](../LAW-0137/surfaces.md), $r=2\pi\alpha'm^2$ and $1/T=q^2r^2/m^4$. The separation scalar has $B_{\rm DD}=A$ in the projected rank-one limit. A null background has $S=P=0$ and gives no static force from mass dependence of the quartics. This avoids a magnetic pin. It does not decouple derivatives of the Maxwell and axion couplings.

[rotation.py](rotation.py) fixes $r_0=.01$, $\alpha=8\pi r_0^2/F(r_0)$ and $b=1$ in the [wave units](wave.md). These **illustrative** choices implement the locked ratio $a=5$. Holding the couplings and wave fixed, doubling the local separation gives $a=1+4F(4r_0)/(16F(r_0))=1.24956861$. At $K=.64$ the two-mode phase relative to the two scalar excitations changes from **+1.920 to −0.480276 rad**. The four-mode rotating result is twice this lifted phase. Phase measurement is modulo $2\pi$. An independent mass and branch calibration is required. This is a local extrapolation before neighboring-center, light-modulus and nonuniversal contact corrections. No fit of the second separation or claimed second-radius astronomical measurement is involved.
