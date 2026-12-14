# Does the common dynamics select an amplitude or geometry?

**No, within the classical assumptions of [issue 328](https://github.com/prabhatg/no-time-physics/issues/328).** The balanced 0111 branch is a better charged-spectrum candidate than the 1110 controls. This criterion supplies no energy preference. All the actual strict rays below have continuous amplitude freedom locally. The balanced finite jet in this study is excluded from this energy comparison.

## Common variational model

Use reduced Planck units. In a four-dimensional $\mathcal N=1$ description let the same functional apply at each geometry,
$$
V=e^K\left(G^{i\bar j}D_iW\,\overline{D_j W}-3|W|^2\right)
 +\tfrac12(\Re f)^{-1}_{AB}D^A D^B,\quad
D_i W=\partial_i W+K_i W,\quad G_{i\bar j}=\partial_i\partial_{\bar j} K .
$$
The kinetic term is $G_{i\bar j}\partial\phi^i\partial\bar\phi^{\bar j}$. This is a supplied effective law. We do not derive the compactification metric, gauge kinetic function or overall scale. See [Blanco-Pillado et al., section 2](https://arxiv.org/pdf/hep-th/0511042) for the F potential and supersymmetric Minkowski Hessian. The holomorphic sector uses a restriction of the deformation framework of [Ashmore et al.](https://arxiv.org/abs/1806.08367). Their heterotic $L_\infty$ formulation includes more than the bundle and shape equations here.

Near either tangent reference the computed mixed cubic is $W=C z_\perp q(s)+\cdots$, with $s$ the invariant bundle coordinates, $z_\perp$ the missing bilinear and $q$ from [the paired cubic calculation](https://github.com/prabhatg/no-time-physics/blob/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0147/audit/physics/physical.md). Use the [strict controls](https://github.com/prabhatg/no-time-physics/blob/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0147/audit/README.md) and the [moving family](https://github.com/prabhatg/no-time-physics/blob/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149/strict/family149.md). Directed cochains obey the exact bundle equation and their triangular traces kill the classical functional and partial shape derivatives. Assume a smooth free quotient, irreducible tangent holonomy, a fixed invariant polarization, local stability and the cyclic comparison. At the charged origin the corresponding D terms vanish locally. Assume all omitted sectors also give $W=F=D=0$. Then the gravity subtraction, F and D contributions each vanish. There is no additional energy equal to the sum of masses. Using that sum would double count fluctuations as a classical potential.

Differentiation along either exact family gives a Hessian null tangent. The F Hessian at this supersymmetric Minkowski point is a positive semidefinite square, and the D contribution is another square for positive gauge kinetic form. This is local semidefinite stability with flat directions. It supplies no isolated minimum. The one-loop vacuum contribution of an exactly degenerate supersymmetric multiplet cancels between equal bosonic and fermionic degrees of freedom in a supersymmetry-preserving regulator. This statement supplies no corrected potential once supersymmetry is broken. Quantum thresholds, nonperturbative terms, the pointwise Bianchi identity, flux and hidden sources have no independent determination here.

## Same-input comparison

Let $Q=q''$, $w=Qa$, $u=dz_\perp$. The leading neutral mass matrix at bundle amplitude $t$ is $C t (u\otimes w+w\otimes u)$ before normalization. Take the common test family with unit reference metric except for a coefficient $k>0$ on 0111 partners 22 and 23. Compare per unit bundle displacement $r=|t|\sqrt{a^\dagger G a}$. Divide squared slopes by $e^{K_0}|C|^2$. The actual ratio of these overall factors between geometries is unknown. The illustration sets them equal. This is a local metric family, with no asserted global realization.

| Central control | Pairs $(L,Q,Q^c)$ | Leading neutral rank / nullity | Each squared slope |
|---|---|---|---|
| Either reference at zero | $(6,4,4)$ | $0/35$ or $0/33$ | Vanishing masses |
| 0111, equal 12,13,16,17 | $(4,3,3)$ | $2/33$ | $5/(4k)$ |
| 0111, pure 16 | $(6,3,3)$ | $2/33$ | $4/k$ |
| 1110, equal 12,13,15,16 | $(5,3,4)$ | $2/31$ | $2$ |
| 1110, exchanged | $(5,4,3)$ | $2/31$ | $2$ |

Equal coefficients on 1110 do **not** give left-right balance. This corrects the earlier kinetics table label. The exchange check in [compare.py](compare.py) carries the displayed quadratic tensors, tangent and metric together. The charged counts are inherited from the prior cochain calculations. A leading nullity counts directions invisible at this order. It is not the dimension of a vacuum family. On 0111 the exact directed family allows eight nearby shapes and four amplitudes, with at least ten pairs. The ninth shape is constrained at a small nonzero central amplitude. At 1110 [the restricted moving calculation](https://github.com/prabhatg/no-time-physics/blob/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0147/audit/geometry.md) has only finite-order evidence for general motion. For example $X_0=Y_0=1$, other velocities zero, fails its second constraint by 3. No all-order moving dimension there is inferred.

At $k=1$ the balanced 0111 slope is smaller, at $k=1/2$ larger, and at $5/8$ equal. Positivity permits the entire interval in this local test. The missing-coordinate phase gives dual orthogonality at the reference if the metric preserves that phase. Then $m_+/m_-\to1$ is a **conditional structural relation for moduli** on existing branches. Supersymmetry breaking may split the pair. No available experiment probing that limit is identified.

## A challenge that keeps both points stationary

In the diagonal Fermat frame use the full diagonal bilinear entries $B_i$ and the local shape coordinate
$$
I=\frac{B_2^3+B_3^3}{\sum_i B_i^3},\qquad s=3I-1 .
$$
This is insensitive to common rescaling, coordinate cube-root phases, exchange of the two factors and permutations within the two coordinate pairs. On this slice $s=0$ at 1110 and $s=1$ at 0111. Changing an occupied diagonal entry gives nonzero derivative at both. We assume a compatible local continuation for this control. A globally defined potential is not inferred. A supplied shape-only term $\Lambda^4|I-d|^2$ gives either preference at the two points by changing $d$, but can shift a stationary point.

The stronger adversarial control is a single real correction
$$
\delta V=\Lambda^4\left[\lambda|s(s-1)|^2+\delta |s|^2(3-2\Re s)\right] .
$$
Both points are stationary. In the two real shape coordinates, divided by $\Lambda^4$, the curvatures at zero are $2\lambda+6\delta$ twice. At one they are $2\lambda-6\delta,2\lambda+2\delta$. For $\lambda>3|\delta|$ all are positive, while $V_{0111}-V_{1110}=\delta\Lambda^4$. Even preserving both stationary points and local stability in this slice permits either sign. The test adds one hypothesized correction at a time. It has no derived microscopic source.

A separate common radial correction $L(r^2-a_*)^2$, $L>0$, has minimum at zero for $a_*\le0$ and at $r^2=a_*$ otherwise, with radial second derivative $8La_*$ there. The phase remains free. This chooses any sufficiently small radius by input. It does not determine one from first principles.

To infer $r$ from a threshold $m_i\simeq c_i r M_{\rm Pl}$ requires independent canonical normalization of $c_i$, a scale match and a measured threshold. A level crosses a chosen window $\Omega$ at $r\simeq\Omega/(|c_i|M_{\rm Pl})$ when higher corrections are negligible. A change in $c_i$ can mask a change in $r$. In ordinary units a supplied vacuum shift changes $H^2$ by $\delta\Lambda^4/(3M_{\rm Pl}^2)$ in a flat Friedmann model holding other sources fixed. No scale, sign, actual threshold or cosmological reading was predicted here.

