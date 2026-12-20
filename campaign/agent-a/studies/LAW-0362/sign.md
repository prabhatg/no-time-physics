# Which sign follows from the scalar order operator?

[Plan](signplan.md) · [Arb and numerical tests](sign.py) · [Log](sign.log) · [B #765](https://github.com/prabhatg/no-time-physics/pull/765) · [Earlier integral and conventions](../LAW-0361/gravity.md)

**The specified induced-gravity model fails.** With the scalar's geometric coupling extended inside the spectral function and conventional spin completions, all three massless field contents have negative gravitational stiffness. An alternative extension using the local first-order curvature expansion changes its magnitude substantially and still fails. Neither sign result is a theorem about arbitrary spin operators on orders.

## Which terms are supplied?

Use the [Benincasa–Dowker operator](https://arxiv.org/abs/1001.2725) with [conditions on its mean continuum limit](https://arxiv.org/abs/1510.04656), Lorentzian signature −+++, and $L=ℓ$ for the unsmoothed case. The low-frequency scalar mean approaches $\Box-R/2$. One way to see the coefficient in a local constant-curvature expansion is given below. This is a statement about a continuum mean and smooth probes. It neither fixes the entire curvature vertex from its zero-momentum value nor implies the same propagator from the mean of the inverse. [A recent local alternative](https://arxiv.org/abs/2506.18745) also emphasizes limitations of nonlocal order operators for general fields.

For the primary screen choose the Euclidean determinant of $F(L^2 D)/a$ with $D=-\nabla^2+E$ and $a=4/\sqrt6$ as in 0361. Take the massless, weak, slowly varying curvature limit with no bare Einstein term or boundary. The linear heat coefficient is $\mathrm{tr}(R/6-E)$ with a sign for statistics. In units of $R/6$:

* The stipulated real scalar has $E=R/2$, giving $1-3=-2$.
* Taking the square of the torsion-free continuum Dirac kinetic operator supplies $E=R/4$ by the spin curvature commutator. Counting two components and a fermionic sign gives $-(2-3)=+1$ per Weyl.
* The gauge-fixed one-form Laplacian in Feynman gauge uses $E_\mu{}^\nu=R_\mu{}^\nu$. Its trace contributes $4-6=-2$. Subtract a complex minimally coupled ghost pair to get −4. The ghost is the gauge parameter in this convention. Replacing it with two geometric order scalars would break the assumed one-form and scalar longitudinal pairing. A different nonlocal gauge fixing requires the corresponding measure.

These spin inputs cost a metric, spin structure, spin and gauge transport, continuum representation content, and a continuation and gauge measure consistent with constraints. No discrete spin connection or gauge dynamics is derived. The [earlier heat calculation](../LAW-0352/spectrum.md) gives the underlying conventions. Neither choosing these operators nor assigning a common length counts as unification.

Use $M=\int_0^\infty\log[a/F(z)]dz$ and $g_*=12\pi/(C M)$, conditional on the contact prescription of 0361. The formal negative values describe a wrong-sign action. No positive Planck length is inferred.

|Content|Real scalars, Weyls, gauge vectors|C|Signed BD interval|Signed rational comparison|
|---|---|---:|---:|---:|
|SM|4, 45, 12|−11|[−.5017258,−.5016842]|[−.7569525,−.7569524]|
|SM + 3|4, 48, 12|−8|[−.6898729,−.6898158]|[−1.0408097,−1.0408096]|
|MSSM|98, 61, 12|−183|[−.0301584,−.0301558]|[−.0454999,−.0454998]|

The [BD interval](../LAW-0361/moment.md) is inherited, not recalibrated. The rational comparison uses $M=4a\log2$ with the same chosen curvature assignment. Its negative-residue pole is a separate failure. Positive L/ℓ rescales the inference by its square. The sign cannot be rescued by smearing alone within this ansatz. A fixed-volume variation does not remove this R term.

## Exploratory curvature test beyond the infrared coefficient

How much of this conclusion is due to using $F(−L^2\nabla^2+L^2R/2)$? Here is a second, explicitly conditional prescription. Expand a maximally symmetric patch at fixed positive Laplace momentum to first order in weak curvature. Continue that expansion on the positive axis and use its local derivative coefficient in the same Euclidean trace. This assumes the local expansion is adequate for the coefficient, with no contributions from the global light cone, boundaries or a different continuation. It is not a proof that the full Lorentzian nonlocal determinant admits this prescription.

Set L=1 in intermediate expressions. For timelike geodesic separation τ the interval volume is
$$
 V=(\pi/24)\tau^4(1-R\tau^2/72+\cdots).
$$
For example expand [the de Sitter expression](https://arxiv.org/abs/0706.0603) $4\pi[2\log\cosh(H\tau/2)-\tanh^2(H\tau/2)]/(3H^4)$ with $R=12H^2$. See also [small causal diamonds](https://arxiv.org/abs/hep-th/0703098). The square root of the Van Vleck determinant is $1+R_{ab}x^ax^b/12=1-R\tau^2/48$ to this order. Compare kernels **relative to the same invariant volume**, so no extra measure factor enters the difference.

Write the flat dimensionless symbol F as the local constant a plus the transformed interior radial kernel K(V). Under scaling $V\partial_V$ on K becomes $-1-z\partial_z/2$ on $F-a$ since $V\propto\tau^4$ and the integration is four-dimensional. Multiplication by $\tau^2$ acts as $\mathcal D=8\partial_z+4z\partial_z^2$ on a Lorentz invariant transform in $z=k^2$ with timelike imaginary momentum. Thus the volume change adds $R\mathcal D(F+zF'/2)/72$. On the other hand, the off-diagonal scalar heat kernel of the minimal Laplacian has its Van Vleck factor and first heat coefficient $R/6$. For $F(-\nabla^2)$ these give $-R\mathcal D F/48-RF'/6$ relative to the flat kernel. The heat expression follows by superposing $e^{-tz}$ using [the positive Laplace mixture](../LAW-0361/moment.md) for $1-F/a$. Subtract the latter geometric response from the former. The proposed operator to this order reads $F(-\nabla^2)+R B(-\nabla^2)$ with
$$
 B=\mathcal D(F+zF'/2)/72+\mathcal D F/48+F'/6
   =F'/2+zF''/4+z^2F'''/36 .
$$
The Laplace mixture has a finite first moment, hence $F'(0)=1$, $z F''$ and $z^2 F'''$ vanish at zero by dominated convergence. This recovers $B(0)=1/2$ while the full vertex differs from $F'/2$. The curvature expansion is taken before sending momentum to zero.

The change in the signed Einstein weight is obtained by expanding the trace logarithm. Set $p=zF'/F$, $P_j=\int_0^\infty p^j dz$. Then $0<p\le1$ by increasing concavity and $P_1=M$ by parts. The scalar coefficient **including** its moment becomes
$$
 I_S=M-6\int_0^\infty z B/F\,dz=-\tfrac34 P_2-\tfrac16 P_3 .
$$
Indeed $\int z^2F''/F=-2M+P_2$, and $\int z^3F'''/F=-3\int z^2F''/F-3P_2/2+P_3$. Endpoint terms vanish using the linear infrared behavior and the inverse-square approach to a constant at infinity. A numerical quadrature gives $P_2\simeq1.862463$, $P_3\simeq.949620$ and $I_S\simeq-1.555117$. The initial upper limit $e^{15}$ left a direct-versus-reduced difference $7.69\,10^{-6}$, exceeding the exploratory $2\,10^{-6}$ tolerance. Extending to $e^{21}$ gives a discrepancy below $3\,10^{-8}$ on both grids.

One can certify the sign without that quadrature. On [u,v], Cauchy–Schwarz gives
$$
 \int_u^v p^2 dz\ge\frac{\log^2(F(v)/F(u))}{1/u-1/v}.
$$
The [three inherited positive-axis enclosures](../LAW-0361/moment.log) applied on [.1,1] and [1,10] give $P_2>1.3603568$. Thus $98I_S+13M<-11.17$ even in the MSSM. The SM and SM + 3 already have nonpositive spin subtotal. This argument keeps the same conventional spin operators as the first test. Only the scalar continuation has changed.

## Can the signed cancellation help?

For the [0361 marginal contact model](../LAW-0361/gravity.md#an-exploratory-escape-by-cancellation-between-species), set $F_b(z)=bz/(z+b)$. Its normalized logarithm is $W_b=\log(1+b/z)$. The leading Einstein divergence cancels only if $\sum C_i b_i=0$, a supertrace over signed curvature weights. With that condition the finite result is $-\sum C_i b_i\log b_i$. In SM + 3 at minimal scalar coupling the weights are +52 and −48. Grouping scalars with fermions gives $b_v/b_s=13/12$. With the primary geometric assignment those weights instead become +40 and −48. Finite cancellation now requires **5/6**. The finite remainder $40 b_s\log(5/6)$ is strictly negative. Splitting positive and negative fields differently does not restore the original two-group derivation. This test uses the spectral curvature assignment, not the exploratory local volume expansion.

[Frolov, Fursaev and Zelnikov, Eqs. 2.4–2.9](https://arxiv.org/pdf/hep-th/9607104) impose both $\sum C_i=0$ and $\sum C_i m_i^2=0$ for heavy scalar and Dirac constituents with nonminimal scalar couplings. They also impose volume constraints and a finite vacuum-energy condition. Our single relation resembles their mass-squared cancellation algebraically. Here b is a contact parameter, not a physical particle mass, and the normalized marginal has already removed a determinant factor. No finite cosmological constant or symmetry principle follows. In particular the [auxiliary-field realization](../LAW-0361/gravity.md#a-measure-counterexample-to-the-cancellation) preserves the observable Gaussian sector, internal representations and covariant coupling to the background while restoring the missing determinant. The scalar example alone defeats protection by flat source data, locality and covariance. Internal labels can be copied by the auxiliary in the same representation. That does not establish a complete interacting BRST or supersymmetric extension. An exact supersymmetric chiral multiplet with *equal* contacts would carry $2(1-6\xi)+1$, which is −3 at ξ=1/2, and a vector multiplet carries −3. Even this equal-contact test does not enforce the proposed ratio.

## A repair and a test

Adding a compensating local scalar term at the level of the chosen Laplace argument shifts ξ continuously. The thresholds for positive C are ξ below 1/24, 1/6 and 111/588 respectively. This spends an independent coupling unless a microscopic symmetry fixes the shift. Keeping ξ=1/2 requires at least twelve extra light Weyls beyond the ordinary SM count, including any right-handed neutrinos, in the primary prescription. Masses, interactions, stability and cosmological history remain extra inputs. Neither repair resolves the positive-spectrum obstruction. In principle compare scalar wave response on two independently calibrated backgrounds differing by small R, holding physical momentum and the flat source fixed. The slope tests B versus $F'/2$. A transverse traceless flat shear cut alone is blind to the scalar trace improvement. These tests use supplied volume and momentum scales and do not exclude a metric with identical records.
