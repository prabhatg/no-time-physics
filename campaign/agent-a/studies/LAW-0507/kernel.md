# Independent audit · How local is the protection?

[Protocol](gate.md) · [Projected kernel calculation](kernel.py) · [Output](kernel.log) · [Previous bound](../LAW-0506/decay.md)

I received the Wilson kernel, the proposed critical striped field and its candidate crossing. I checked the crossing and derived the projected tail, determinant support and all-centers arguments below. These are tests of configuration-wise locality. They do not determine typical decay in a determinant sample.

## First check on LAW-0506

I find the six-face argument valid for the specified Wilson action. The outer j-edge of face ij anchored at x starts at $x+e_i$ and belongs to none of the other five faces. This permits conditioning one edge at a time even with a correlated measure. If the single-link density relative to Haar is bounded by h, the largest chord X at the site satisfies
$\Pr(X\le s)\le\min(1,(hs/2)^6)$.
Integration gives $\mathbb E X^{-p}\le 6(h/2)^p/(6-p)$ for $0<p<6$. In particular the fourth moment of the reciprocal suffices even for coincident endpoints. In the conjugated equation the endpoint estimate gives $X_y^2|f_y|^2\le16|f_y|$. It is safe to divide when nonzero, and otherwise the real-part estimate already forces the solution to vanish on every site with nonzero chord. The rest of the argument does not require independence.

One extension at zero bare mass concerns the exchange contraction of a neutral pair. Put $S=D_W^{-1}$ for the **unshifted** Wilson operator of 0506, $r$ the endpoint distance, and $\ell$ its random cost distance. Pointwise,

$$
\|S_{xy}\|\,\|S_{yx}\|\le F e^{-2\lambda\ell},\qquad F=256/(X_x^2 X_y^2).
$$

Cauchy–Schwarz with $p=5$ above gives $\|F\|_{5/4}\le 256[6(h/2)^5]^{4/5}$. Split at $\ell=r/4$ and use Hölder on the exceptional set. For $h\le17$ the product expectation is at most

$$
256[6(h/2)^5]^{4/5}
\big[e^{-\lambda r/2}+50^{1/5}(.98)^{r/5}\big],
$$

so even this two-line term decays at least at rate $2\times10^{-12}$ per step. Fixed bounded spin matrices cost only a constant. This does not bound annihilation, disconnected contractions or correlations of purely local loops. A physical neutral resonance need not reside in the isolated exchange term with positive spectral weight. A charged threshold needs its own physical dressing and positive spectral interpretation. An exponentially renormalized string or division by another decaying reading changes the argument. The shifted kernel here has a negative scalar offset, and the overlap determinant has no inherited bounded polynomial degree. Neither the original decay proof nor this extension transfers automatically.

## A striped field at every Wilson height inside the free one-species interval

Write $B=D_W(0)-\rho$, $H=\gamma_5 B$, $Q=\gamma_5\operatorname{sign}H$, $D_m=(1+m/2)I+(1-m/2)Q$. Use $0<\rho<2$, with the study at $\rho=1$. Take the compact links

$$
U_2(x)=\exp[i(-1)^{x_1}\theta],\quad U_{1,3,4}=1,\qquad
c=\cos\theta=(2-\rho)/2,\quad s=\sin\theta>0.
$$

The elementary 12 flux alternates by sign with magnitude $2\theta$. Use a two-site cell in direction 1 with Pauli matrices X exchanging its sites and Z distinguishing them. At zero transverse Bloch momenta and momentum k in direction 3,

$$
B=A+i\gamma_3\sin k,\qquad A=bI-X+i s\gamma_2 Z,\qquad b=c+1-\cos k.
$$

Here $A^\dagger\gamma_3=\gamma_3 A$. Put $R=\sqrt{b^2+s^2}$ and $M=bX+i s\gamma_2 XZ$. Then $M=M^\dagger$, $M^2=R^2 I$ and

$$
B^\dagger B=(R^2+1+\sin^2 k)I-2M .
$$

The spectral projections $P_\pm=(I\pm M/R)/2$ each have rank four. Their singular values are $r_\pm=\sqrt{(R\mp1)^2+\sin^2 k}$. At $k=0$, $R=1$ and the small block vanishes. On this block $\|A P_+\|=|R-1|=O(k^2)$. Therefore the polar factor $Q=B(B^\dagger B)^{-1/2}$ has one-sided limits differing by

$$
 Q(0^+)-Q(0^-)=2i\gamma_3 P_+(0).
$$

No choice at the exact zero repairs this jump. A small kernel eigenvalue alone would not establish this result.

## The tail and its interpretation

Set $P=P_+(0)$ and project $f(k)=\operatorname{tr}(P\gamma_3 Q)/(4i)$. Direct spin trace gives

$$
 f(k)=\frac{\sin k}{2}\left[\frac{1+u}{r_+}+\frac{1-u}{r_-}\right],
 \qquad u=(bc+s^2)/R.
$$

This function is periodic, smooth away from zero and tends to $\pm1$ from either side. Integration by parts on each side gives

$$
 \int_{-\pi}^{\pi} \frac{dk}{2\pi} f(k)\sin(nk)=\frac{1}{\pi n}+O(n^{-2}).
$$

This is a **transverse momentum projection**, hence a coherent sum across sites. It is not a $1/n$ pointwise lower bound on a four-dimensional propagator. A uniform exponential bound on the kernel would give absolute summability, a continuous Bloch symbol, and exponential decay after transverse summation. At all $k\ne0$ on the line above the symbol is continuous in an open neighborhood. A continuous representative equal almost everywhere must agree there, so changing a set of measure zero cannot fix the obstruction. For $0\le m<2$ the off-diagonal tail of $D_m$ is multiplied by $1-m/2$. This concerns the operator itself, independent of any particle interpretation of its inverse.

The [calculation](kernel.log) checks 48 eight-dimensional Hermitian eigensystems and projected Fourier integrals using $2^{17}$ midpoint nodes. At $\rho=1$ the scaled coefficient $\pi n$ times the integral is 1.000059 at n=32 and 1.000025 at n=512. The midpoint error grows for high n at fixed node count. The smooth control at $\rho=1$ has $f=\sin k$ on the uniform X=+1 branch. An initial control mistakenly retained the critical-stripe projector, which mixes the two free branches. Its failed equality prompted the explicit projector selection in the control.

## Does the determinant remove the witness?

On an even torus use antiperiodic boundary conditions in direction 3 and periodic conditions in the other three, absorbing any unwanted imposed seam phases into flat gauge holonomies. At fixed $k_3=k$ the identity $A^\dagger\gamma_3=\gamma_3 A$ still holds with **all** transverse sites retained. The Hermitian $C=\gamma_3 A$ gives

$$
 \gamma_3 Q=(C+i\sin k)(C^2+\sin^2 k)^{-1/2}.
$$

Since $\sin k\ne0$ on the even antiperiodic grid, H is invertible and the imaginary part on the right is definite within each k block. An eigenvector of Q at −1 would have real expectation of $\gamma_3 Q$, a contradiction. Thus $D_0$ is invertible too. Unitarity and gamma-five Hermiticity pair the nonreal eigenvalues, with positive real eigenvalues of $D_m$ whenever invertible and $0\le m<2$. The determinant is strictly positive here, even at m=0. Invertibility and positivity persist in finite-volume open neighborhoods of the witness.

The two allowed momenta $\pm\pi/L$ have projected values differing by nearly 2 as L grows. Any volume-independent all-center bound $C_0 e^{-\mu d(x,y)}$ with $\mu>0$ would bound that difference by a constant times $2\pi/L$, since the first longitudinal moment of the bound is summable. Use shortest signed displacements on the torus and absorb the antiperiodic winding signs in the coefficients. For each proposed pair of constants the contradiction at sufficiently large L entails a strict violation in at least one matrix block, which persists in a neighborhood by continuity. Such a neighborhood has positive probability under both Haar and the one-flavor determinant-weighted measure. This rules out common all-field, all-volume constants even after discarding null sets. The probabilities may shrink extremely rapidly with L.

## A stronger statement for infinite independent Haar links

Almost surely **even constants allowed to depend on the realized field cannot control every center** on the infinite independent Haar lattice. For each integer j, require every link in a box of radius j to approximate the stripe within $1/j$. This has strictly positive probability, with infinitely many disjoint independent trials. Almost surely all these events occur somewhere, by countable intersection. Translate the field to these successive centers. The translated Hermitian kernels $H_j$ converge strongly to the infinite periodic stripe $H_*$ by uniform boundedness, finite range and convergence on finitely supported vectors.

The limiting operator has no square-summable zero eigenvector. Fourier transformation in direction 3 gives $H_*^2\ge\sin^2 k_3$, and the zero set of the right side has zero measure. Consequently $\operatorname{sign} H_j$ converges strongly to $\operatorname{sign} H_*$. For example, approximate the sign by a continuous function equal to it outside a small symmetric interval. The squared error on a fixed vector is bounded by four times its spectral weight in that interval. Bound this weight above by a continuous cutoff supported in twice the interval, take the strong limit and then shrink the interval. No atom remains at zero. The same argument permits any bounded convention of size at most one at zero.

If a single exponential estimate held for all sites of the realized field, translations would retain those constants. The estimate would pass to each limiting matrix element, contradicting the projected discontinuity. The proof extends to any stationary ergodic measure giving positive probability to every required finite-box neighborhood. We have **not** shown that an infinite-volume determinant measure has this property. Positivity at each finite volume alone does not establish it.

This leaves open exponential decay in expectation, at a typical center with a center-dependent prefactor, or below a nonzero mobility edge in the actual ensemble. Distinguish the sufficient smoothness theorem of [Hernández, Jansen and Lüscher](https://arxiv.org/abs/hep-lat/9808010) and the localization tests of [Golterman, Shamir and Svetitsky](https://doi.org/10.1103/PhysRevD.71.071502). Their results do not measure the one-flavor compact ensemble here. The stripe is a stress test of the strongest locality demand. It cannot decide the existence of an electron, photon, autonomous clock or physical ruler.
