# Which finite-string gap?

Use the flat, noncompact, fixed-moduli [LAW-0137 trace and normalization](../LAW-0137/surfaces.md). Here $g^2=2\pi g_s$, $r=2\pi\alpha' m^2$, $m=gf$. Keep the four-derivative term at zero external momentum. The finite-r calculation keeps massive oscillator dependence at that order. It does not keep higher external gradients or higher surfaces. The quadratic 37 and Möbius terms cancel at matched closed lengths. This differs from matching a standalone field theory with a common DRED regulator. One must match the microscopic coupling and field coordinates before combining orders from the two prescriptions.

## Short and long strings

For two distinct physical D3 labels the 33 annulus has a relative twist. Before projection the Riemann spin sum in two planes is proportional to

$$\theta_1((z_1+z_2)/2)^2\theta_1((z_1-z_2)/2)^2.$$

Its first term is quartic. Using $\theta_1'(0)=2\pi\eta^3$ cancels the nonzero oscillators against the two twisted denominators and free directions. The quartic numerator is proportional to $(z_1^2-z_2^2)^2$. See [Douglas et al., Appendix A](https://arxiv.org/pdf/hep-th/9608024) for the parallel-brane calculation. Nonlinear angle corrections first enter at higher degree. An infinitesimal relative tilt is a relative field with one transverse index after T-duality. Thus use the linearized relative two-form with $F_{aI}=\partial_a(y_0-y_j)_I$ in canonical units. Equivalently expand $\mathrm{tr} F^4-(\mathrm{tr} F^2)^2/4$ in the extended tangent space. Its pure tangent piece in Lorentz signature is $4(S^2+P^2)$ and its two-gradient piece is $4T_{\rm EM}^{ab}\partial_a(y_0-y_j)\partial_b(y_0-y_j)$. This fixes the mixed normalization independently of the mass derivative at zero displacement.

Projection interchanges the distinct-label blocks. Their only net factor is the image counting already fixed by the light trace. Each of the two short sectors contributes 4 per spectator to the photon coefficient and the same coefficient on the ND difference. The image flips DD alone. The image of the probe shares its ND tilt and the 37 and crosscap terms are independent of the absolute ND coordinate. Independence of the mass alone would **not** exclude a gradient contact. Here a rigid probe tilt lies within the invariant seven-brane worldvolume. At quadratic gauge order the only common-tilt effect is the induced metric variation of the Maxwell term. Its combined loop coefficient vanishes in this prescription. The image cylinder starts at quartic. These statements assume the stated flat boundary conditions, no worldvolume flux on the D7s and the LAW-0137 projection. Extra brane kinetic operators or a different compactification need new matching.

At zero ND displacement the remaining normalized DD term from the probe image, 37 and Möbius sectors is

$$F(r)=2+4\int_0^\infty x e^{-x}\theta_4(0\mid ix/(2r))^4\,dx.$$

The [two representations](modes.py) use modular quadrature and the odd winding sum of LAW-0137, with cutoff doubling. The six reviewed scripts include [Agent B's independent threshold](e2_threshold.py). Here F is a function, distinct from the field strength. With $v=1$ at the origin, or $v=(1+\kappa t)^{-2}$ for the displaced short mass in the same short-sector model, the loop difference is

$$A^{\rm loop}-B_R^{\rm loop}=F+8Nv-8(N+1)v=F-8v.$$

**Agent B's inference holds for the isolated loop matrix.** At the origin the gap is strictly between −6 and −2. It is the relative eigenvalue test after subtracting the disk from the matrix, before diagonalizing.

## Adding the disk

A disk carries one trace over Chan–Paton labels, as in [Myers, discussion of Eq. 54](https://arxiv.org/pdf/hep-th/9910053). In a commuting background with only the probe pumped, it contributes solely to the probe diagonal. With physical D3 stiffness T define

$$D=\frac{16\pi^2 f^4}{2T}=\frac{8\pi^2 r^2}{g^2}=\frac{4\pi r^2}{g_s}.$$

In the canonical pair $(y_0,\sqrt N y_s)$, where $y_s$ is the displacement of each stack member, the truncated contact is

$$M=\begin{pmatrix}D+8Nv&-8\sqrt N v\\-8\sqrt N v&8v\end{pmatrix},\qquad A_D=D+8Nv+F.$$

The free translation of the loop interaction no longer has zero pump response. The disk still respects constant shifts because it couples to gradients. The other $N-1$ stack differences have coefficient $8v$. In particular, subtracting D from both eigenvalues would implement a different experiment. The old relative projection gives $F-8v+D/(N+1)$, while the gap to the largest eigenvalue is

$$G_+=F-\frac{128Nv^2}{h+\sqrt{h^2+256Nv^2}},\qquad h=D+8(N-1)v.$$

The square root is strictly positive. The two ND modes avoid each other. DD can cross the upper ND response. Since $A_D$ exceeds the lower eigenvalue, the sign is the sign of $\det(A_DI-M)=F(h+F)-64Nv^2$. At $v=1$ the unique critical disk strength for a fixed F is

$$D_c=(8-F)(1+8N/F).$$

**Uniqueness along a fixed coupling.** The product representation of $\theta_4$ gives $0<\theta_4^4<1$, monotonic in $x/r$. Dominated convergence gives $F(0^+)=6$ and $F(\infty)=2$. Integration by parts with $H=\theta_4^4$ yields
$0<-r F'=4\int_0^\infty(x-2)x e^{-x}H\,dx<16/e^2<3$.
The logarithmic slope of $D_c$ is bounded by $(-rF')\,8/[F(8-F)]<2$ since $F(8-F)\ge12$. D grows with exponent 2 from zero to infinity. This proves a single crossing in the truncation. [Roots](modes.log) · [40 comparisons](modes.csv)

Taking $r\to0$ first gives −2. Taking $g_s\to0$ first at fixed r gives F, then +6 as r vanishes. These are limits of the **normalized** difference. The unscaled scattering signal also depends on f. With $r=\rho\sqrt{g_s}$ the leading zero is $\rho_*=\sqrt{(3+4N)/(6\pi)}$. The first string correction to F is $O(r^2)$ by scaling the integral for $6-F$ with $x=r z$. Near this zero it competes with the field two-loop correction of order $g_s$. The root values in the table test the truncated generator only. At fixed r and small coupling the eigenvector rotation term of order $1/D$ likewise competes with omitted surfaces. One must match the full matrix at the next order before assigning a physical precision to the crossing.
