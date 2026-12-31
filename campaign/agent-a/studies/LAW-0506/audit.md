# Independent audit · Is the reference field stable and how large is the induced charge?

[Calculation](audit.py) · [Output](audit.log)

I received the four-label mixing rule, masses and Wilson kernel. I derived a positive three-momentum representation by summing the fourth Fourier direction. This check applies to the axis-independent T of the first protocol. A different directional mixing need not admit the reduction to these same Wilson masses. Throughout, the response is the Hessian of the fermionic effective action at fixed links, **before** averaging the compact fields. It does not prove deconfinement.

## Global comparison at fixed modulus

Write the coefficient of a forward hop as $-U_j P_j^-$ with $P_j^\pm=(1\pm\gamma_j)/2$, and of a backward hop as $-U_j^* P_j^+$. The diagonal is $4+m$. Work on an even periodic torus of sides at least four and absorb any spin seam into the links. For positive m the real part of D is bounded below by m, since the Hermitian part of the kinetic term is half the covariant graph Laplacian. The same inequality holds for the restricted blocks. The gamma-five Hermiticity and open right half-plane spectrum give strictly positive real determinants.

Reflect across two opposite bond cuts normal to j and order the second half in reflected coordinates. Rephase the independent boundary sites so the crossing link variables are +1 at the forward end and −1 at the other. Denote these signs by S, zero in the interior. Put $X=(1-S\gamma_j)/2$ and $Y=(1+S\gamma_j)/2$ on the boundary and zero elsewhere. With full half-blocks A,B,

$$
D=\begin{pmatrix} A&-SX\\ -SY&B\end{pmatrix},\qquad
\mathcal R(A)=\gamma_j A^\dagger\gamma_j .
$$

The map $\mathcal R$ produces the admissible mirror because conjugating by $\gamma_j$ reverses the signs of all tangential gamma matrices. Within the reflected coordinates the tangential links are copied and the normal links are conjugated. Let $G=YA^{-1}X$ and $H=Y\mathcal R(B)^{-1}X$. The Schur determinant identity gives

$$
\det D=\det A\,\det B\,\det(1+G H^\dagger).
$$

The plus sign uses $X\gamma_j=-SX$ and $Y\gamma_j=SY$. The absolute mixed determinant is at most the geometric mean of $\det(1+GG^\dagger)$ and $\det(1+HH^\dagger)$ by Cauchy–Schwarz on exterior products of graph columns. Thus the log determinant cannot exceed the average of the logs for $(A,\mathcal R(A))$ and $(\mathcal R(B),B)$. This works simultaneously for all positive masses and positive multiplicities.

Use the maximal-count argument of [LAW-0505](../LAW-0505/flux.md). Choose a maximizing field with the largest number of flat elementary squares and straight winding products equal to −1. Both reflected fields also maximize. All crossing squares of the mirrors are flat, and straight winding products normal to the cuts are −1. Tangential cycles and internal squares are copied, preserving their mean number of successes. A failed square or winding would admit a cut strictly increasing the mean count, impossible. Hence the flat field with antiperiodic twists in all four directions globally maximizes the determinant. This proves existence and a semidefinite Hessian of minus log determinant. It does not prove uniqueness or control the entropy of competitors. At m=0 one can take the continuous finite-volume determinant limit.

The algebra builds on [the earlier reflection comparison](../LAW-0505/flux.md) and the [determinant reflection method of Zhang, Theorem 9](https://hexagonmath.org/pdf/2612.00394v1#page=8). The complementary boundary spin projectors are specific to Wilson parameter one. This determinant comparison is distinct from Hilbert-space positivity of time transfer. Direct $4^4$ tests use 1,024 by 1,024 Wilson matrices. At masses .001, .3 and 8, reflected random halves satisfy the determinant identity to $10^{-8}$ in logs and beat the original field in the averaged comparison. The flat antiperiodic reference beats all tested fields and shifted flat twists.

## Transverse response without choosing a physical time

Choose the external Euclidean momentum q along x and a transverse link y. Write k for the three remaining loop momenta, $Y=\sin k_y$, $C=\cos k_y$ and

$$
A=1+m+\sum_{i\ne x}(1-\cos k_i),\quad B=\sum_{i\ne x}\sin^2 k_i,\quad
h=\cosh E=\frac{A^2+1+B}{2A},\quad s=\sinh E,\quad
p=A-h,\quad \Delta=2As.
$$

The propagator denominator is $2A(h-\cos k_x)$. Its reciprocal has Fourier coefficients $e^{-E|n|}/\Delta$. For $n>0$ the propagator numerator in the nth coefficient is therefore $p-s\gamma_x-i\sum_{i\ne x}\gamma_i\sin k_i$ with the sign of s reversed at negative n. The vertex is $V_y=Y+i\gamma_y C$. Taking the spin trace of $G_n V_y G_{-n} V_y$ gives $-8L e^{-2En}/\Delta^2$, where

$$L=s^2-Y^2(p+C)^2=(Cp-Y^2)^2+B-Y^2 \ge0.$$

Here $p^2+B=s^2$. The diamagnetic vertex cancels the total bubble at zero momentum by periodic differentiation in infinite volume. The off-zero kernel becomes $16L\sum_{n>0}e^{-2En}(1-\cos nq)/\Delta^2$ averaged over k. Summing yields

$$
\Pi_y(q)=\left\langle
K_k\frac{4\sin^2(q/2)}{1+\sin^2(q/2)/s^2}
\right\rangle_3,
\qquad K_k=\frac{2Lh}{\Delta^2 s^3}.
$$

It is strictly positive for nonzero axial q modulo periods at m>0. Every transverse label has the same quadratic coefficient $K=\langle K_k\rangle_3$. The fourth-order coefficient in audit.log is the pure Euclidean axial coefficient $-\langle K_k(1/12+1/(4s^2))\rangle_3$. It is **not** a real photon dispersion coefficient. One would also need the mixed momentum term. The small-gap quadratic integral grows as $\log(1/m)/(6\pi^2)$ from the small sphere around k=0, with finite remainder about .013391999.

For an independent direct check put $x_\pm=k_x\pm q/2$, $M_\pm=A-\cos x_\pm$, $R_\pm=M_\pm^2+B+\sin^2 x_\pm$, with unmarked M,R at q=0. The full integrand is

$$4\left[
\frac{(2Y^2-1)M_+M_-+2Y^2C(M_++M_-)-B-\sin x_+\sin x_-+2C^2Y^2}{R_+R_-}
-\frac{CM-Y^2}{R}\right].$$

The four-dimensional evaluator includes the explicit contact term. It agrees at q=.37 with the Fourier reduction at masses .1,.3,1 and 8 to better than $2\times10^{-9}$ absolute. The positive three-dimensional method splits the octant by its largest angle and maps that angle to $m\sinh u$. The script tests refinement before reporting results.

## Normalization and an obstruction at any label count

The background-field calculation has precedents including [Hasenfratz and DeGrand, Eq. 6](https://arxiv.org/pdf/hep-lat/9304001#page=4). To avoid normalization ambiguity, the Wilson heavy expansion here has square spin trace $\operatorname{tr}(P_x^- P_y^- P_x^+ P_y^+)=-1/2$. Eight oriented starts and the fourth-order logarithm factor give $K\sim(m+4)^{-4}=16\kappa^4$ in U(1). For a normalized SU(3) plaquette this corresponds to the [standard $48\kappa^4$ shift](https://pos.sissa.it/430/177/pdf#page=3). At m=40 the ratio to the asymptote is 1.01042.

For n orientation labels with off-diagonal entries $1/(n-1)$ and no diagonal transitions, the heavy eigenvalue of the mixing is $-1/(n-1)$. A bipartite site rephasing and rescaling give $n-1$ masses $M=(n-1)(4+m)-4$. For $n\ge3$, $A\ge A_0=4n-7$. Since $L\le s^2$ and $h\ge(A^2+1)/(2A)$,

$$
K(M)\le \frac{2(A_0^2+1)}{(A_0^2-1)^3},\qquad
4\pi(n-1)K(M)\le \frac{4\pi\,104}{24^3}<.095.
$$

Indeed $h/(h^2-1)^{3/2}$ decreases, and $(A_0+3)(A_0^2+1)/(A_0^2-1)^3$ decreases for $A_0\ge5$. For two labels both branches are light. With four labels the heavy contribution is only .00210270 and the total inverse coupling at the specified benchmark is **11.1049387334**. More labels cannot supply the missing inverse coupling within this determinant estimate.

The numerical bridge presumes a unit charged pole, unrenormalized dispersion and a physical long-distance Coulomb regime. Bare positive Wilson mass need not equal the observed electron gap. At zero bare gauge stiffness there is no weak bare coupling to control fluctuations. This audit establishes a fixed-link result. Its normalization does not establish that the averaged theory realizes the particles assumed in the bridge.
