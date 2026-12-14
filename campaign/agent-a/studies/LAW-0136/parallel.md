# Control first · parallel D3s

Work in a local type IIB probe approximation with flat asymptotics, constant dilaton, one separated D3 and N sources. Coordinates along 0123 have signature $(-+++)$. The dimensionful physical transverse coordinate is $Y^i$ and $r_\perp$ is the separation. Supply string tension $1/(2\pi\alpha')$, $g_s$, $\hbar=c=1$, the D3 solution, the RR potential and the disk action. Use one endpoint's canonical charge $q^2=2\pi g_s$, $\alpha=q^2/(4\pi)$, with vanishing source gauge fields. The source stack is held fixed. A dynamical relative U(1) would have a different canonical normalization.

$$T=\frac{1}{(2\pi)^3g_s\alpha'^2},\qquad
H=1+\frac{4\pi g_sN\alpha'^2}{r_\perp^4},\qquad m=\frac{r_\perp}{2\pi\alpha'}.$$

The warped line element is $H^{-1/2}dx_\parallel^2+H^{1/2}dY^2$. Factor $H^{-1/2}$ from the pullback before taking the determinant. The RR gauge has vanishing pullback at infinity. With $K=T/H$ the result is

$$\mathcal L=-K\sqrt{-\det(\eta+H\,\partial Y\cdot\partial Y+F/\sqrt K)}+K-T.$$

The Wess–Zumino coupling cancels the static radial force. It has no derivative Hessian here. A constant shift of the four-form potential changes the reference energy. Treating it as a worldvolume volume term would change the bending problem.

| Reading at zero bias | Quantity fixed | What it leaves free |
|---|---|---|
| Flat static Hamiltonian per coordinate volume in this RR gauge | T | H and hence the cone coefficient |
| Small tilt in a calibrated, unscaled Y | $KH=T$ | Same ambiguity for a different reason |
| Tilt in the locally rescaled displacement $\sqrt H Y$ or volume coefficient in the factored metric | K | Conversion of that displacement to Y |
| Canonically normalized two-photon two-scalar stress interaction | $\beta=H/T=1/K$ | Overall additive energy |
| Four-photon amplitude | $A=C=1/(2K)$ in this action | Whether the mixed vertex actually follows it |

For $\phi=\sqrt T Y$ the quadratic scalar coefficient is one. Write $S=(E^2-B^2)/2,\ P=\mathbf E\cdot\mathbf B$ and $\mathcal T^{ab}=F^{ac}F^b{}_c+\eta^{ab}S$. Varying the Maxwell action with the induced metric gives $\beta\mathcal T^{ab}\partial_a\phi\partial_b\phi/2$. A single scalar has quartic $\beta[(\partial\phi)^2]^2/8$. These two derivatives of the same action can be tested independently. A common translation of all branes does not measure the relative separation.

## Direct characteristic and pressure calculation

Take $B_z^2=X$ and a wave along x at fixed separation. The symmetric inverse of $\eta+F/\sqrt K$ has diagonal $(-1,D^{-1},D^{-1},1)$ with $D=1+X/K$. A rank-one determinant variation gives the scalar quadratic form $KH\sqrt D(\omega^2-k_x^2/D)$. For the photon use $U=-K\sqrt{1-2S/K-P^2/K^2}$. The two eigenvalues for squared speed and the mechanical readings agree,

$$1-XU_{SS}/U_S=(1+XU_{PP}/U_S)^{-1}
=-p_b/\rho_b=dp_b/d\rho_b=1/D,$$

where $\rho_b=K\sqrt D,\ p_b=-K/\sqrt D$. The subscript denotes the bending sector. If a fixed reference offset $c_0=T-K$ is also assigned a pressure $-c_0$ by coordinate-volume bookkeeping, then

$$(\rho-c_0)(p+c_0)=-K^2.$$

For $T=2,\ K=1,\ X=3$, using the uncorrected ratio yields $1/2$ instead of $1/4$. This bookkeeping pressure is distinct from a metric variation of a bulk plus brane action. The WZ integral of a form is metric independent at fixed potential. Gravity requires bulk and source variations together. With magnetic bias $\partial_{r_\perp}\mathcal L=X^2\partial_{r_\perp}(1/K)/8+\cdots$. Supply a pin or use the local principal symbol. A freely static biased brane has not been established.

## What loop matching does and does not buy

In the decoupling comparison subtract the asymptotic disk inverse tension **before** expanding in powers. With $\kappa=(H-1)/T=8N\alpha^2/m^4$, the predicted coefficients of $(S^2+P^2)$ and $S(S^2+P^2)$ are respectively

$$\kappa/2=4N\alpha^2/m^4,\qquad \kappa^2/2=32N^2\alpha^4/m^8.$$

The off-diagonal oriented strings give N massive charged vector multiplets in this convention. The first result follows also from the heat kernels in [c1](c1_loops.py). The sextic is a comparison with the leading large-N two-loop result in brane variables, with a vanishing one-loop sextic. At finite string scale the expansion of $(1/T+\kappa)^2/2$ also has a cross term. Distinguish this algebra from an independent two-loop calculation. Protection of the four-derivative term on the rank-one Coulomb branch does not by itself fix higher orders or every multi-modulus background.

Ordered as $S^4,S^2P^2,P^4$, the one-loop and candidate determinant tensors in this comparison are

$$8N\alpha^2 q^4 m^{-12}(1,2,1),\qquad
\kappa^3(5,6,1)/8.$$

No shift in a single scale rotates one tensor into the other. The isolated one-loop contribution to $n_z^2-n_y^2$ is $-16N\alpha^2 q^4 X^3/m^{12}$ in the decoupled weak-field expansion. For $\lambda_q=Nq^2$, the ratio of the first prefactor to $\kappa^3$ is

$$\frac{\pi^2}{4N^2\alpha^2}=\frac{4\pi^4}{\lambda_q^2}.$$

Multiply by $8/5$ to compare the $S^4$ components. Doubling N at fixed q divides the ratio by four while changing the coupling regime. Doubling N at fixed $\lambda_q$ leaves it unchanged. Both canonical coefficients then scale as $N^{-3}$. Large coupling gives formal suppression of this **one term** relative to the classical probe. The extrapolation of the full octic to that regime is uncontrolled here. A finite-N all-orders split and an exact planar match both remain open.

[Symbolic verification](warp.py) · [results](warp.log) · [independent octic check](c6_d3d3.py)

Physical inputs and qualifications come from [Dine and Seiberg](https://arxiv.org/abs/hep-th/9705057), [Maldacena](https://arxiv.org/abs/hep-th/9709099), [Buchbinder, Petrov and Tseytlin](https://arxiv.org/abs/hep-th/0110173) and [Kuzenko on the field redefinition needed for the comparison](https://arxiv.org/abs/hep-th/0410128). We use the leading probe approximation and the stated charge convention throughout.
