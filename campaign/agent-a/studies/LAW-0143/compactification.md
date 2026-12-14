# From internal geometry to the tidal symbol

## What is derived

Choose M-theory, large smooth fluxless Calabi–Yau threefold X of SU(3) holonomy, an interior Kähler vacuum and eight supercharges. Exclude singular gauge enhancement, background sources and nonzero-mode excitations. This selects a **family** of 5D effective theories. It leaves X and its vacuum unexplained.

Let $\omega_I$ span integral free degree two cohomology. Expanding the eleven-dimensional three-form gives $A^I\wedge\omega_I$, $2h^{2,1}+2$ real periods on three-cycles and a 5D three-form dual to a scalar. Metric deformations give $h^{1,1}$ real Kähler and $2h^{2,1}$ real complex-structure scalars. The volume, dual scalar and two periods give the universal hyper. One vector joins the graviton. Thus

$$n_V=h^{1,1}-1,\quad n_H=h^{2,1}+1,\quad d_B=8+4n_V+4n_H.$$

These are physical **bosonic** polarizations. No propagation calculation for the fermions is claimed. All continuous gauge factors here are Abelian. Wrapped objects carrying charge are additional massive probes.

Compute $C_{IJK}=\int_X\omega_I\omega_J\omega_K$ and $c_I=\int_Xc_2(X)\omega_I$. The eleven-dimensional cubic and gravitational topological terms reduce with precisely these internal integrals. In the convention of [Castro et al., Eqs. 13–15 and 78–79](https://arxiv.org/pdf/0801.1863) the ordinary component Chern–Simons term has magnitude $C_{IJK}\epsilon A^I F^J F^K/24$ inside the Einstein normalization. The mixed term is specified below. Fix the sign of the alternating tensor as in 0142. A simultaneous orientation reversal changes the parity-odd signs.

For a smooth anticanonical hypersurface in a product of projective spaces of total dimension four, put $D=\sum_i(d_i+1)H_i$. Adjunction gives $c(TX)=\prod_i(1+H_i)^{d_i+1}/(1+D)$. Integrate by multiplying by D and taking the ambient top coefficient. Weak Lefschetz gives one degree-two generator per factor. Use $\chi=\int c_3=2(h^{1,1}-h^{2,1})$. [Exact calculation](geometry.py) · [Results](geometry.log)

| X | Independent nonzero C | c | Euler | Hodge pair | V, H |
|---|---|---|---:|---|---|
| Quintic in ℙ⁴ | 111 → 5 | 50 | −200 | 1,101 | 0,102 |
| Bicubic in ℙ² × ℙ² | 112,122 → 3 | 36,36 | −162 | 2,83 | 1,84 |
| Tetraquadric in (ℙ¹)⁴ | distinct indices → 2 | four 24s | −128 | 4,68 | 3,69 |

A separate physical use of the same topology is the smooth wrapped M5 string. [Maldacena, Strominger and Witten, §3](https://arxiv.org/pdf/hep-th/9711053) give $c_L=P^3+c_2\cdot P$, $c_R=P^3+c_2\cdot P/2$ including center of mass. The quintic hyperplane gives 55 and 30. This checks normalization of the integers, independently of the wave question.

## Matching to canonical fields

Write $N(t)=C_{IJK}t^It^Jt^K/6$, $h=t/N(t)^{1/3}$, $G=-\partial\partial\ln N$. At h, $G_{IJ}=N_I N_J-N_{IJ}$, $Gh=N'$ and $h^TGh=3$. Choose $G$-orthonormal tangent columns $e_a$ satisfying $N_I e_a^I=0$. With Einstein term R the kinetic terms are $-G_{IJ}(F^IF^J/4+\partial h^I\partial h^J/2)$. Thus

$$F^I=h^I F^0/\sqrt3+e_a^I F^a,\quad \delta h=e_a\chi^a,\quad
\alpha=(4G_5/\pi)^{2/3}(c\cdot h)/192,\quad
\rho_a=(c\cdot e_a)/(c\cdot h).$$

Here 0 labels the canonical graviphoton. Restore units from $G_5=\pi/4$ with $c_{\rm light}=\hbar=1$. Assume $c\cdot h\ne0$. The topological integers alone determine neither α in meters squared nor the vector direction. The shape invariant is

$$b=\rho^T\rho=\frac{c^TG(t)^{-1}c}{(c\cdot t)^2}-\frac13.$$

Use the standard Weyl-multiplet completion of the mixed Chern–Simons invariant. Keep just the terms contributing to the order-reduced quadratic symbol linear in a Ricci-flat tide. Suppress contracted curvature and field-strength indices. In mostly-plus signature, with the common Einstein prefactor removed,

$$\mathcal L_4/\alpha \doteq
\mathrm{GB}-\tfrac12 C_{\rm Weyl}F^0 F^0+
\frac{\epsilon A^0 RR}{2\sqrt3}
+\sum_a \rho_a\left(\chi^a\mathrm{GB}+\tfrac12\epsilon A^a RR+
\sqrt3 C_{\rm Weyl}F^a F^0\right).$$

Two matching routes give the same relative coefficients.

1. In the off-shell equations cited above eliminate $v=-N_I F^I/4=-\sqrt3 F^0/4$ at leading order. The curvature term is $c_Ih^I/192$ in their units. After signature conversion the Weyl–vv, Weyl–Fv and derivative-v terms give respectively −1/2, +1, −1 for the diagonal gauge term in α units. For the last use the Bianchi contraction $\nabla_aF_{bc}\nabla^b F^{ca}=-(\nabla F)^2/2$, then integrate by parts and commute derivatives, giving $(\nabla F)^2\doteq R_{abcd}F^{ab}F^{cd}$ modulo Ricci, divergence squared and boundaries. Only Weyl–Fv has the explicit free vector index for cross mixing.
2. In the on-shell basis of [Cai et al., Eqs. 2.12–13](https://arxiv.org/pdf/2603.18180), set $X^I=h^I$, $X_I=N_I/3$, $\lambda_I=\alpha c_I/(c\cdot h)$. Then $D_{IJ}=3\lambda_I X_J-\tfrac92(\lambda\cdot X)X_I X_J$ contracted symmetrically gives $3(F^0/\sqrt3+\rho_a F^a)F^0/\sqrt3-9(F^0/\sqrt3)^2/2$ in α units. Other displayed matter terms start above quadratic order here. Ricci terms are redundant after projection.

This uses a known supersymmetric completion. The partial direct 11D reduction of [Grimm, Mayer and Weissenbacher, §§3.3–3.4](https://arxiv.org/pdf/1702.08404) leaves uncertainties in the gauge sector. The calculation does not derive every Wilson coefficient independently from eleven dimensions.

## Why hypers stay on the background cone here

* In Einstein frame the curvature coefficient scales as $e^{-u/3}\int c_2\wedge J$ with $u=\ln N(t)$. Scaling J cancels this factor exactly at fixed h. The pairing is independent of complex structure in the smooth family. Constant axions drop out. In the cited reduction Ricci couplings and equation-of-motion squares drop out on the leading null quotient. Quartic scalar gradients vanish at quadratic order. The ungauged composite SU(2) curvature starts at two hyper gradients. A compensator alone would give no proof for physical hypers.
* Independent selection test. Assume elastic propagation intertwines the four preserved null supercharges acting on the counterwave. Strip off the common oscillator module. [Dedushenko and Witten, Eq. 4.1](https://arxiv.org/pdf/1411.7108) give the remaining spins $0$ (two copies per hyper), $1/2$ (vector), $3/2$ (gravity). A linear traceless tide requires spin 2 in the map from one multiplicity space to another. The sum of spins excludes every hyper entry and the vector–vector entries. Gravity–vector and gravity–gravity each allow one reduced tensor per species pair. This conditional argument does not classify arbitrary hyper invariants or prove a quantum Ward identity for a nonelastic background.

Consequently the hypers still propagate, gravitate and interact. Their **first-order tidal shift** vanishes for this response. Giving a single hyper a bare scalar–GB coupling introduces a column of squared norm 28 on diag(1,2,−3) for unit strength, in conflict with the selection premise. Fluxes, varying moduli, symmetry breaking or extra operators require fresh matching.
