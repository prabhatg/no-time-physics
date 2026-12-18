# The transverse photon on the D4 triangle lattice

The scalar invariant count alone does not fix the poles of a matrix-valued gauge action. This calculation keeps all twelve edge variables per site, including the eight extra modes at zero momentum. The action follows the triangular plaquette proposal of [Celmaster, Phys. Rev. D 26, 2955 (1982)](https://doi.org/10.1103/PhysRevD.26.2955). No claim of priority is made.

## Action and free Hessian

Use integer sites of even coordinate sum. The coordinate unit is $a$ and the nearest distance is $\sqrt{2}a$. Momenta in this note are dimensionless, in units of $1/a$. Take the compact U(1) action $\beta\sum_\triangle (1-\cos\theta_\triangle)$, counting each unoriented elementary triangle once. For each of twelve unoriented edges per site there are eight common-neighbor completions, giving **32 triangles per site**. Every root is of the form $r=s_i e_i+s_j e_j$ with two signs. At the edge midpoint write its Fourier amplitude as

$$A_r=s_i a_{ij}+s_j a_{ji},\qquad i\ne j.$$

This is a change of basis with squared norm factor two, respecting $A_{-r}=-A_r$. Define $c_i=\cos(p_i/2)$ and $h_i=\sin(p_i/2)$. The edge Hessian divided by β has diagonal 8. For two distinct oriented representatives r and v with $z=r\cdot v=\pm1$, the two possible common endpoints give $-2z\cos[p\cdot(r-zv)/2]$. All other off-diagonals vanish. Summing the signs yields Hessian **$8\beta K$** in ordered-pair coordinates, where

$$
(K a)_{ij}=2a_{ij}-
\sum_{k\ne i,j}(c_j c_k a_{ik}+h_i h_k a_{kj}).
$$

The gauge vector $a_{ij}=h_i c_j$ is null. At zero momentum K has four row-constant zero modes and eight row-difference modes with eigenvalue 3. The latter are called optical modes here. They must be eliminated before identifying physical propagation. The local free field-strength correlators can only couple to the gauge quotient.

## All directions through sixth order

This is a tree calculation. For pole finding use bilinear contractions, continued to complex momentum, and write $P^2=\sum_i p_i^2$. Set $a_{ij}=c_j(f_i+b_{ij})$ with $\sum_{j\ne i} b_{ij}=0$. The diagonal change of variable C with entries $c_j$ is invertible near zero. Write $T=CKC=T_0+T_2+T_4$ by homogeneous degrees in h. In the next expressions f is a four-vector, repeated across each row when acting with T. Define

$$
H_n=\sum_i h_i^n,\quad D=H_2,\quad L=h\cdot f,\quad
M=\sum_i h_i^3 f_i,\quad A=\sum_i h_i^2 f_i^2,\quad N=f\cdot f,
$$

$$ U_i=D f_i-h_i L,\qquad W_{ji}=h_j f_i-h_i f_j.$$

Then $(Tf)_{ij}=(1-h_j^2)(U_i-h_jW_{ji})$. With $\Pi$ the orthogonal projector onto row differences, put $t=\Pi T_2 f$ and $t_4=\Pi T_4 f$. Direct contraction gives

$$
Q_0=f^T T f=(2-D)(DN-L^2)+D A+H_4 N-2LM,
$$
$$
t_{ij}=U_i/3-h_jW_{ji},\qquad
t^2=H_4N+DA-2LM-(D^2N-DL^2)/3.
$$

Eliminating b gives a Schur complement. Its quadratic form to sixth order is

$$ Q_{\rm eff}=Q_0-t^2/3-2t^T t_4/3+t^T T_2 t/9+O(|p|^8). $$

At leading order the physical branch has $D=O(|p|^4)$ and $L=O(|p|^3)$, by the Maxwell quadratic form $2(DN-L^2)$ in temporal gauge. In homogeneous sixth-degree terms one may therefore set $D=L=0$ to obtain

$$
t^T t_4=-H_6 N,\qquad t^T T_2t=-4H_6N+2H_4 A-2M^2.
$$

At fourth order the transverse coefficient is $2D+2H_4/3=P^2/2+O(|p|^6)$. Thus $P^2=O(|p|^6)$ on the corrected branch and $D=-H_4/3+O(|p|^6)$. Inserting this into the sixth-order terms yields

$$
Q_{\rm eff}=(2D+2H_4/3+2H_6/9)N-2(L+M/3)^2+O(|p|^8).
$$

For nonzero spatial momentum at the light cone, set $f_0=0$ by the gauge freedom $f\mapsto f+\alpha h$. The longitudinal spatial direction has nonzero leading curvature of order $|\mathbf p|^2$. Its stationary equation gives $L=-M/3+O(|p|^5)$, so the square contributes beyond sixth order. Both transverse modes therefore obey

$$
0=P^2-\frac{1}{240}\sum_i p_i^6+O(|p|^8).
$$

With $p_0=iE$, $p=|\mathbf p|$, and $\mathbf n=\mathbf p/p$, the result is

$$ E^2=p^2+\frac{1-\sum_{i=1}^3 n_i^6}{240}p^6+O(p^8). $$

The on-shell quartic and the sextic polarization splitting both vanish. The common sextic **raises** the energy off axis. If all species had even this same positive correction, a collinear parent could still have more energy than two equal-momentum massless daughters. Degeneracy alone would not imply decay closure.

## Exact symmetry slices and the optical pole

Choose $n=1,2,3$ equal nonzero spatial components k, followed by zeros. Here n counts active components. Put $x=h_0^2,\ y=\sin^2(k/2)$. Where the third spatial component is zero, row 3 alone is closed under K. Its determinant is $2[4-c_0^2c_1^2-c_0^2c_2^2-c_1^2c_2^2-c_0^2c_1^2c_2^2]$. For n=2,3, take amplitudes odd under coordinate exchange $1\leftrightarrow 2$. These are $a_{10},a_{12},a_{13},a_{01},a_{31}$ and their exchanged negatives. For n=2 the last coordinate decouples and is omitted here. The resulting blocks have the following exact dispersion polynomials, up to nonzero constants.

| Spatial ray | Block | Polynomial |
|---|---|---|
| Axis | Row 3 | $2xy-3x-3y$ |
| Face | Row 3 | $(y-3)(xy-x-2y)$ |
| Face | Odd | $-x^2y-4xy^2-18xy+18x-4y^3+36y$ |
| Body | Odd | $x^2y^2-x^2y-2xy^3+2xy^2-12xy+6x+y^4-y^3-12y^2+18y$ |

Near zero the acoustic solutions have $x=-\sinh^2(E/2)$ and $E^2=n k^2+(n^3-n)k^6/240+O(k^8)$. The respective sextics in total spatial momentum are $0,1/320,1/270$. For the axis $\cosh^2(E/2)=(4-\cos^2(k/2))/(1+2\cos^2(k/2))$ exactly. The two face polarizations can differ beyond the displayed order.

For the face odd block at $y=1/2$, the roots are $x=8\pm\sqrt{99}$. The larger root exceeds one and corresponds to $p_0=\pi+iE_{\rm opt}$ with $\cosh^2(E_{\rm opt}/2)=x$. It survives in a physical channel. The cofactor for the odd $a_{12}$ coordinate is $(3-y)[(2+y)^2-(1-x)]$, nonzero there. The corresponding spatial link $a_{12}-a_{21}$ has vanishing gauge variation at these momenta. To check a local spatial observable, write $B=a_{12}, C=a_{13}$ in the odd subspace with $a_{31}=0$. The triangle with successive edges $e_1-e_2,e_2+e_3,-e_1-e_3$ and its point inversion have linearized curls, up to sign, $2B-2e^{\pm ik/2}C$. They cannot both vanish for $B\ne0$ and $k=\pi/2$. Thus the second solution gives an alternating factor $(-1)^t$ in a coordinate-layer Fourier description, even though an acoustic polarization can have no such pole. An extrapolation of a polynomial derivative truncation to the cutoff is unreliable.

## Reflection and transfer

**Analytical, pure compact gauge theory.** Choose coordinate 0 as the reflection normal. Even and odd layers have different spatial site parities. No triangle spans more than one layer interval. At a site plane the Boltzmann factor splits into a real positive plane weight and two reflected half weights. Conditional on the plane spatial links, the halves integrate independently with Haar measure. The reflected norm of a gauge-invariant half observable is the integral of an absolute square. This gives site reflection positivity. Equivalently integrate the links between layers with half the spatial action at each end to get a strip kernel B from even to odd spatial links. The reverse strip is its adjoint by reflection. On finite spatial sections with reflection-compatible boundaries, the two-layer transfer is $B^\dagger B$, positive semidefinite on gauge-invariant states. Reconstruct energies on its nonzero spectrum after vacuum normalization.

A pure one-layer coordinate translation is not a symmetry of the lattice. The alternating optical pole precludes interpreting the unshifted Fourier convention as a positive one-step spectrum in that channel. A two-layer transfer folds this sign. Site positivity rules out interpreting the optical state as a negative-norm ghost from its oscillation alone. This proof supplies no fermionic reflection theorem, no choice of time direction from records and no strict finite-range continuous real-time evolution.

## Verification

[Exact symbolic replay](gauge.py) builds the Hessian independently from edge incidence, checks the Schur contractions including homogeneous sixth-order reduction on the null cone, constructs the reduced blocks and solves their series. [Output](gauge.log) lists all four projected determinants. The interpretation of the physical poles, stationarity argument and transfer construction above are analytical.
