# Why mass matching cannot erase gravitational response

## Starting action and state budget

At LAW-0099's broken minimum use Planck coordinates $u=U-1/2$, $Y=U+\bar U$, six geometry and stabilizer fields $z=(T,X)$, one spectator A and 40 chiral singlets $S_j$. Let $r=\sum|S_j|^2$. The local model in the previous units is

$$
K_{\rm ch}=-3\log Y-\tfrac34 |u|^4+\|z\|^2/Y+|A|^2+r/Y+|u|^2(r-2r^2),
\qquad W=w+\sum_i\lambda_i X_i\sinh T_i+\tfrac w2\sum_j S_j^2.
$$

The scalar potential is $e^{K_{\rm ch}}(\|DW\|^2_{K^{-1}_{\rm ch}}-3|W|^2)$ in the inherited units, using the inverse Kähler metric. The U auxiliary field breaks supersymmetry. A 1 TeV gravitino absorbs the Goldstino. Its four massive physical states balance the four real U,A scalars. The two graviton helicities balance the massless A spinor. Each geometry pair has four real scalars and two Weyl fields of mass $\sqrt{e_i}(10^6\,\mathrm{GeV})^2/M_P$, with $e_i$ from [the calibration](candidate64.json). The visible symmetric-phase addition has 12 massless vectors, 52 massless Weyl fields and 80 massless real scalars, then 104 real scalars and 52 Weyl fields at 1 TeV. The last group includes 12 gauginos and 40 spectator fermions. These are inherited assumptions. The later electroweak deformation changes this list.

## Global spin transport

On Euclidean flat space identify a translation by L with a transverse rotation θ. Choose the lift connected to periodic spinors. For the n-th image on the rotation axis the distance is nL. Removing the local zero image, the effective action per four-volume times $L^4$ in the stated gauge is

$$
-\sum_{j,n>0}(-1)^{2j}d_j\chi_j(n\theta)
\frac{(m_j L)^2 K_2(n m_j L)}{2\pi^2 n^2}.
$$

Here j runs over species including scalars, and $d_j$ counts copies of each representation. The massless kernel is $1/(\pi^2n^4)$. Away from the axis radius R adds $4R^2\sin^2(n\theta/2)$ to the squared distance. The axis density for an intermediate twist is a heat-kernel diagnostic, without a claim to a separately measurable local stress tensor. The two pure spin structures at 0 and $2\pi$ are homogeneous.

For a rotation t let $v=2+2\cos t$ and $s=2\cos(t/2)$. In flat covariant gauge the scalar, spinor, massless vector, massive gravitino and massless graviton characters are

$$
1,\quad s,\quad v-2,\quad (v-2)s,\quad
\frac12[v^2+2+2\cos(2t)]-2v .
$$

The vector loses a complex scalar ghost. The symmetric tensor loses the two real vector ghost contributions in de Donder gauge, with the usual conformal contour prescription. The massive vector-spinor loses its gamma trace and longitudinal spinor, leaving the spin-3/2 character including helicities ±1/2. This physical constrained count implements the super-Higgs spectrum without counting an extra Goldstino. It does not evaluate the full off-shell supergravity ghost complex on curved space. Compare [rotating higher-spin partition functions](https://arxiv.org/abs/1512.03353).

At a full turn every fermionic odd image changes sign. For any finite free spectrum with a physical fermion and no compensating holonomy the change is strictly negative. Bosonic terms have not moved, and every odd fermion kernel is positive. No addition of physical free species restores equality for both spin structures. This test changes spin boundary conditions. It does not assert that supersymmetry should survive a thermal boundary.

| Gravitino mass × L | Isolated change | With symmetric visible fields |
|---:|---:|---:|
| .1 | −3.698706 | −46.404705 |
| 1 | −3.540018 | −42.120127 |
| 5 | −2.932426 | −25.715134 |
| 20 | −2.878635 | −24.262780 |

[All images](images.csv) · [Checks](geometry.log). A momentum integral of $\log\tanh(\sqrt{p^2+(mL)^2}/2)$ per fermionic degree verifies the differences within $2.2\times10^{-12}$. At $4\pi$ the periodic answer returns. In a separate chiral multiplet with scalar R charge 1 and spinor charge zero, turning on an internal phase t/2 for the scalar gives the identical character s. This is a representation identity. The broken model does not have the required continuous R symmetry.

## Curvature and the spin connection

Consider a real scalar compared to one real spinor component after removing statistical sign and normalizing the leading volume term. The squared Dirac operator is $-\nabla^2+R/4$ with spin connection. The scalar uses $-\nabla^2+\xi R$. Divide out the common mass exponential. On the unit four-sphere, scalar eigenvalues are $n(n+3)+12\xi$ with multiplicities $(2n+3)(n+2)(n+1)/6$. Per spinor component use $(n+2)^2$ and $(n+1)(n+2)(n+3)/3$. On the product use the square of the two-sphere traces with eigenvalues $3n(n+1)$ and $3(n+1)^2$ and multiplicities $2n+1$ and $2(n+1)$ respectively. Add $12\xi$ once to the scalar product eigenvalue.

Both have R=12. The normalized scalar minus spinor trace has linear term $(1/4-\xi)R t$. At $\xi=1/4$ the endomorphisms are identical. The remaining difference at order $t^2$ is the connection term. The spin trace of $\Omega_{\mu\nu}\Omega^{\mu\nu}$ per component is $-R_{\mu\nu\rho\sigma}^2/8$, giving $+R_{\mu\nu\rho\sigma}^2/96$ in the difference. The two invariants are 24 and 72. [Direct sums](curved.csv) give .2499992 and .7499861 under extrapolation, ratio 2.999954. This coefficient governs a **local** logarithmic term. A local curvature counterterm changes the renormalized action. This alone cannot determine the cosmological constant. See [heat-kernel conventions](https://arxiv.org/abs/hep-th/0306138) and [Dirac eigenspinors](https://arxiv.org/abs/gr-qc/9505009).

## Timelike metric probe

Now use the cut in the stress-tensor two-point function, which polynomial counterterms cannot cancel. An external transverse traceless timelike source of invariant energy E couples as $h_{\mu\nu}T^{\mu\nu}/f$. It is a virtual source with five rest-frame polarizations. A single on-shell massless gravitational wave in vacuum cannot produce this timelike pair. Normalize to $E^3/(960\pi f^2)$, the width for one massless real scalar. With $x=m^2/E^2$ and $\beta=\sqrt{1-4x}$ the open-channel weights are

$$
w_s=\beta^5,\quad w_D=6\beta^3(1+8x/3),\quad
w_V=\beta(13+56x+48x^2),\qquad w_\gamma=12.
$$

Below threshold set the weight to zero. The Proca limit contains an extra longitudinal polarization. The scalar improvement term vanishes on a traceless transverse polarization. [Direct computation](stress.py) contracts five explicit polarization tensors with scalar momentum pairs, gamma-matrix traces and electric, magnetic and mass terms of the vector. At four positive ratios the largest relative discrepancy from the formulas is below $5\times10^{-15}$. Compare [spin-two decay conventions](https://arxiv.org/abs/hep-ph/0101316).

The crucial sign follows from summing squared matrix elements over physical final states. In a unitary theory there is no fermion minus sign between distinct final states in this cut. Interactions can modify amplitudes and produce interference within a final state. They cannot give negative total spectral density. For four real scalars plus one Dirac field of equal mass the flat counts cancel and $4w_s+w_D>0$ above threshold.

A dimensionless Euclidean response with three subtractions is $3Q^2\int_{4m^2}^{\infty}s^2 w(m/\sqrt s)\,ds/(s+Q^2)^4$, writing w as a function of mass ratio. It removes polynomial terms through quadratic order in momentum squared. The matched example gives .02991, 2.32981, 9.70629 and 9.99700 for Q/m=.1,1,10,100. [Direct checks](stress.log) · [Broken matter response](response.csv). Higher dimension local operators may add analytic terms. The discontinuity is the cleaner discriminator. This result excludes cancellation of all physical metric response. It does not exclude protection of a constant alone.

## Interactions with identical masses

A conserved fermionic charge Q with $[H,Q]=0$ and $\{Q,Q^\dagger\}=2H$ pairs positive energies in the graded trace, assuming a compatible domain, regulated trace and supersymmetric boundary conditions. A state annihilated by both charges has zero energy in that algebra. The argument is for a rigid supersymmetric control. A flat coincident list of masses gives no such operator.

For an explicit rival add $g\,{:}\phi^4{:}/4!$ to one real scalar, normal ordering in infinite flat space. Hold the mass and vacuum subtraction fixed there. Wick contraction on the periodic circle gives

$$
L^4\delta V=\frac g8\left[\sum_{n=1}^\infty
\frac{mL K_1(nmL)}{2\pi^2 n}\right]^2+O(g^2).
$$

This is the interaction contribution from two loops. Evaluating the finite tadpole as a momentum integral agrees within the registered threshold. At mL=1 the coefficient of g is .000152505. A constant subtraction common to all circumferences cannot remove this function. The quartic is a permitted low-energy deformation under scalar parity. It explicitly changes the interacting law relative to a supersymmetric completion.

## Broken-vacuum escape

Take $U=1/2-x$ real, $Y=e^{-z}$, $x=(1-Y)/2$ with other fields zero. In units of $M_P^2m_{3/2}^2$ the inherited potential and exact field metric are

$$
V=\frac{3 e^{3z-3x^4/4}Y^2x^2}{1-x^2Y^2}(1-x/Y+x^4/4),\qquad
G=\tfrac32(1-x^2Y^2).
$$

The metric stays positive along this path. The potential turns negative at z=1.10067627. The extrapolation to large z is far outside the calibrated local region. Use ordinary Euclidean Einstein equations for a spherical radius a in inverse gravitino masses. With $E_m=Gz'^2/2-V$, evolve $a'=\sqrt{1+a^2 E_m/3}$ and $G z''=V'-G' z'^2/2-3Gz'a'/a$, where derivatives on V and G denote field derivatives. Start with regular center and zero field velocity. Since $dE_m/d\rho=-3(a'/a)Gz'^2$, losing positive energy before reaching the origin precludes the expanding flat exterior.

[All 46 shots](shots.csv) undershoot through central z=12. The positive-potential control has no allowed start under this criterion. No bracket formed. The recorded integrals end at the failure event and **are not bounce actions**. There is no lifetime estimate or proof of stability. Other directions, the constrained gravitational boundary and the full interacting metric remain open. Compare [gravitational tunneling equations](https://arxiv.org/abs/1806.10339).
