# How a surface can weigh an interior gravitational wave

## The hidden packet

Consider free transverse traceless (TT) data on a large region. Compact data exist. For example, apply the fourth-order polynomial $k^4\Lambda$ of [0442](../LAW-0442/locality.md) to a compact symmetric seed. Call the result h and set $\dot h=-\partial_z h$. Both curvature moments and all their finite derivatives vanish on a distant shell. Its instantaneous linear boundary charges equal those of empty space. Yet the canonical wave energy is positive and so is the z momentum, $\int|\partial_z h|^2/(32\pi G)$. A functional of instantaneous first-order local boundary data alone must fail. This applies even with a finite observation history shorter than the quiet interval. An initial constraint on additional data can escape it.

## Accumulate the impulse, then let it source the same law

In vacuum evolve two STF records U,V with $\dot U=E$, $\dot V=B$. Initialize them to satisfy $E=CV$, $B=-CU$. These identities persist by the [first-order evolution](boundary.md). A quiet past fixes integration constants for a passing pulse. Arbitrary initial data instead require the inverse spatial operator $K=(-\Delta)^{-1}$ on nonzero TT modes, $U=-CKB,\ V=CKE$. A constant tide would integrate without bound. We apply this rule only to the radiative sector.

Set $\kappa=1/(8\pi G)$, or 1/2 in study units. Define $(A\times B)_i=\epsilon_{ijk}A_{jl}B_{kl}$. The proposed second-order gravitational source is

$$
 \rho_w=\tfrac{\kappa}2(U:U+V:V),\quad
 j_w=\kappa U\times V,\quad
 \sigma_w=\rho_w I-\kappa(UU^T+VV^T).
$$

Each column is a source-free Maxwell pair. The familiar curl identities give $\dot\rho_w+\mathrm{div}\,j_w=0$ and $\dot j_w+\mathrm{div}\,\sigma_w=0$ pointwise. This supplies a conserved triplet to the *same* first-order equations for $E_2,B_2$. Consequently the quadratic boundary field contains the missing energy and momentum. Its exterior constraint tail must be present in the initial data. There is no instantaneous transmission from the packet. This is perturbative through order two in a chosen frame. Neither iterative closure at cubic order nor boost covariance is established.

In vacuum reconstruct $h=2KE$, so $U=-\dot h/2,\ V=Ch/2$. The integrated energy equals

$$
 H=\frac{1}{16\pi G}\int(E:K E+B:K B)
 =\frac{1}{64\pi G}\int(\dot h:\dot h+\partial_i h:\partial_i h).
$$

A competing instantaneous rule replaces U,V by $\tau E,\tau B$ in the source. It also conserves in vacuum, yet a monochromatic wave has $H_{\rm instant}/H=\tau^2\omega^2$. Calibrate at ω. At twice that frequency the surface mass is **four times** the work-normalized mass, a 300% excess. A finite constant-coefficient derivative polynomial in curvature cannot reproduce $1/k^2$ down to zero frequency. Within a mixture with ratio $a+b\omega^2$, two frequency calibrations force $a=1,b=0$. Extra fields, filters and restricted bands lie outside that uniqueness test. The [pulsar comparison](data.md) rejects the instantaneous choice under the stated conversion.

### Does the work come from matter?

For an externally generated TT stress S, use $E=CV-S,\ B=-CU$, $\dot V=B,\ \dot U=E-S$. This gives exactly the d=−1 source evolution. It implies $\ddot h-\Delta h=4 S$ in study units with $h=2K(E+S)$. The wave energy gains $-2\kappa U:S=\dot h:S/2$ and the integrated momentum gains $-\int S:\partial_i h/2$ by integration by parts. A reciprocal source must receive the negatives. The energy normalization here uses the work of strain on stress. General matter requires the constrained sector and nonlocal projection if these TT variables are used directly. The reciprocal matter dynamics have not been derived for arbitrary sources.

## A reproducible gluing test

[packet.py](packet.py) uses a periodic $25^3$ grid, centered differences and a plus-polarized point seed. Solve both quadratic constraints in Fourier space with the minimum-norm STF lift. For a required divergence v set $q_i=\sin k_i,\ z=-i\hat v,\ R=q^2$. The lift is $[qz^T+zq^T-(q\cdot z)(I+qq^T/R)/2]/R$, zero homogeneous mode. The periodic box serves as a numerical constraint test. The coordinate weights are used only on nonwrapping cuts.

|Region|Energy from corrected faces|z momentum from corrected faces|Energy from raw quadratic faces|
|---|---:|---:|---:|
|Quiet outer shell|1.360840|0.748535|1.360840|
|Lower patch|0.524658|0.304810|0.602539|
|Upper patch|0.836182|0.443726|0.758301|
|Oblique cut|1.233582|0.720947|1.158691|

The first-order result on the outer shell is exactly zero. Corrected second-order charges agree with separate volume sums within $10^{-10}$, including the oblique cut. This tests the constraint solution and oriented cancellation. The input to that solution was the volume stress. It is not an inference of a hidden wave from a blank shell.

**Lattice obstruction.** Straight substitution of centered derivatives gives continuity residuals 0.09460 and 0.10809. A product of two centered waves can hit the Nyquist zero. For example a right characteristic $\cos(\pi j/2-t)$ has time-dependent alternating squared amplitude while the centered divergence of any site field has zero alternating component on an even periodic ring. For a quadratic flux F use the polarized link value $[F(a+b)-F(a)-F(b)]/2$ on neighboring fields a,b, with a forward minus backward face balance. It obeys the split product identity and removes both residuals below $10^{-10}$. This fixes local transport. It does not make the link current identical to the site current used in the instantaneous constraint solve. A single local lattice evolution propagating both sets of equations is still missing.

## A second audit with rotations

[Barnett, sections 8–9](https://doi.org/10.1088/1367-2630/16/2/023027) already explains why position crossed with a gravitational Poynting vector misses angular momentum. Here it is a stringent test of a *source* choice. Put $j^{\rm can}_i=\kappa U:\partial_i h/2$ and $s=\kappa U\times h/2$. Integrating the column curl by parts for a localized wave gives

$$
 \int j_w=\int j^{\rm can},\qquad
 \int x\times j_w=\int(x\times j^{\rm can}+s).
$$

The rotation generator acts on both tensor indices. It requires $2s$. In a circular quadrupole beam pattern put $t=\cos\theta$, plus and cross amplitudes $A=(1+t^2)/2,\ B=t$ in quadrature. One index carries $\omega J_z/H=\int_{-1}^1 2tAB\,dt/\int_{-1}^1(A^2+B^2)\,dt=2/3$. The full m=2 radiation carries 2. Thus the bare torque is **2/3 of the correct torque**. The pure electric quadrupole at each frequency spans one irreducible l=2 representation. Within it any vector operator has a single reduced matrix element since spin 1 occurs once in $2\otimes2$. The same fraction applies to net angular momentum for a superposition of those quadrupoles. This does not address current multipoles or strong-field binaries.

A possible improvement changes no integrated energy or linear momentum. With $Q_{ij}=-(\kappa/4)(h\times\partial_j h)_i$ one has $\dot s_i+\partial_jQ_{ij}=0$ for the free wave. Add

$$
 \delta j=\tfrac12\nabla\times s,\qquad
 \delta\sigma_{ij}=\tfrac12(\epsilon_{ikl}\partial_k Q_{lj}+\epsilon_{jkl}\partial_k Q_{li}).
$$

The divergence of $\delta j$ vanishes, the additional momentum balance holds, and $\int x\times\delta j=\int s$. Unity is forced within multiples of this improvement if the full physical rotation generator is required. It uses h, an additional integrated record. The correction can change pointwise energy-flow bounds. Its matter completion is open.

[angular.py](angular.py) checks a spinning compact packet. For the centered stencil $[D_i,x_i]$ is the neighbor average, so the spin in the bare moment is $s_{\rm lat}$ with row i of U averaged along i. The integrated z orbital and lattice spin terms are −0.146484 and −0.100586. Adding half the curl of $2s-s_{\rm lat}$ gives the chosen continuum rotation target −2.576172 on that snapshot. The naive spin identity missed by 1.114258. This is a finite-spacing warning, not an exact continuous rotational symmetry of a cubic grid.
