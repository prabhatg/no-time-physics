# Six area records and a gravitational connection

**H15, geometric version.** Ask what an observer could infer from an ensemble of oriented closed circulation histories before assigning them lengths. A closed worldsheet in four dimensions has a distributional dual two-form whose integral over a transverse surface counts signed crossings. Its ordinary exterior derivative vanishes away from ends. Conservation survives linear smoothing in a chart. We postulate six families of such currents and examine smooth nondegenerate patches. Neither the number of families nor a continuum limit follows from a single phase. Compare [string fluid currents](https://arxiv.org/abs/1305.6961).

## Which observations give one geometry?

Label the families by antisymmetric internal pairs $IJ$ with $I,J=0,1,2,3$. Use a common area conversion $A_0$. Write $B^{IJ}$ for smoothed signed crossings times $A_0$. There is no prescribed spacetime metric. Supply dimension, differentiable structure, orientation, internal $\eta={\rm diag}(-1,1,1,1)$, and the following strong alignment law on a chosen branch,

$$
B^{IJ}=e^I\wedge e^J,\qquad \det e\ne0,\qquad
g=\eta_{IJ}e^I\otimes e^J .
$$

This is the simple coframe sector of constrained BF gravity. At fixed labels the coframe is unique up to common sign. A relative linear map with identity exterior square preserves every two-plane, hence their intersections, hence every line. It is scalar with square one. Internal Lorentz changes are a label freedom under which the metric is unchanged. A choice of time orientation still matters. In [64 examples](geometry.py) the two-by-two minors reconstruct the coframe from overlapping three-by-three blocks using their cofactor matrices, choosing the positive branch near identity. This reconstruction test has a more restricted domain than the uniqueness argument.

**Closure alone fails.** In a chart let $B^{ij}=s_{ij}dx^i\wedge dx^j$ with positive constants. The six entries $(2,2,2,1,4,2)$ in order 01,02,03,12,13,23 are individually simple and closed. The complementary products are 4, 8 and 2. A common coframe would make them equal. Even their product and all three time planes match a uniform array with entries 2. Independent crossing counts need an additional correlation rule.

**Duration and distance separately.** For a positive diagonal coframe with edge readings $d_i$, $s_{ij}=d_i d_j$. The proper time on edge 0 is $\sqrt{s_{01}s_{02}/s_{12}}/c$, and edge 1 has length $\sqrt{s_{12}s_{13}/s_{23}}$. A purely spatial measurement fixes a length without the three time planes. All three time planes alone are unchanged by $(d_0,d_i)\to(2d_0,d_i/2)$ for spatial $i$. Their product cannot determine either duration or range separately. A radial clock on a small 0451 loop can count proper time with $\Omega_{\rm loc}R_*=c$. Turning radians into seconds requires stable tension and a prepared excitation. A pulse distance additionally uses the common light cone and a return path. These are intervals reconstructed from area records within the assumptions. The observer does not derive causal order, the sign of time or a thermodynamic arrow.

## The obstruction from conservation

Ordinary conserved labels give $dB=0$. More generally allow local comparison with a Lorentz connection $\omega$. Set $T^I=De^I$ and $u=\sum_J\iota_J T^J$ with contractions by the dual frame. Then

$$
DB^{IJ}=T^I\wedge e^J-e^I\wedge T^J=0
\ \Rightarrow\ T^I+e^I\wedge u=0
\ \Rightarrow\ 4u=0 .
$$

The implications use contraction on $J$ followed by a second trace. Thus $T=0$. With ordinary labels $de^I=0$, so locally $e^I=dX^I$ and the metric is **flat**. Defect singularities or nontrivial global identifications can remain. Smooth nonzero curvature in this region requires changing the conservation rule.

With covariant closure the compatible Lorentz connection is unique. The difference of two candidates would be antisymmetric in its first two frame indices and symmetric in its last two, forcing zero by cycling. [Two 24-dimensional linear maps](geometry.log) have full rank on all 64 frames. The first takes torsion to area change. The second maps Lorentz transport to that change. The calculation recovers the input connection using the measured change of the areas. $D^2 B=[F,B]=0$ follows from the first Bianchi identity. It does not determine the dynamics. For example a spatially flat expanding coframe $e^0=dt,e^i=e^{Ht}dx^i$ has torsion-free transport at any constant $H$ but fails the zero-cosmological-constant vacuum equation when $H\ne0$.

Continuous Lorentz rotations cannot act nontrivially and continuously on exact integer tuples in a fixed flux lattice. Connected orbits there are single points. A changing local basis must operate on coarse quantities, or require new microscopic states and rules. Covariant closure replaces independent conservation of six species. No microscopic law taking that step has been proved here.

## Dynamics and the charge swap

Propose an oriented action per small loop from the pairing of its area and the dual infinitesimal holonomy. For curvature $F=d\omega+\omega\wedge\omega$ use natural units and

$$
S=\frac1{32\pi G}\int\epsilon_{IJKL}e^I\wedge e^J\wedge F^{KL}
+S_{\rm loop}[X,\theta,g].
$$

Here $S_{\rm loop}$ is the [0451 action](../LAW-0451/model.md) restricted to constant phase stiffness $1/(2\pi)$ with induced metric from $g$. There is no independent scalar strain. Vary $\omega$ first. The loop has orbital angular momentum but no independent spin-connection current, giving covariant closure. Vary the coframe and eliminate torsion to get $G_{\mu\nu}=8\pi G T_{\mu\nu}$. This is the familiar Palatini action. The area-holonomy pairing, universal matter coupling and $G$ are postulates. Varying six unconstrained area forms in the vacuum pairing gives flat curvature instead. A cosmological volume term is also allowed. The construction does not generate the required alignment or fix vacuum energy.

Diffeomorphism invariance and the matter equations give $\nabla_\mu T^{\mu\nu}=0$. This includes tension, phase, motion and external apparatus when present. In a stationary spacetime the associated Killing energy is conserved. In an isolated radiating system include the outgoing gravitational flux in the asymptotic balance. There is no general local gravitational energy density or universally conserved total energy in an expanding universe. The static binding approximation below counts interaction energy once.

Linearize about a flat solution in harmonic gauge. Trace reversal gives $\Box\bar h_{\mu\nu}=-16\pi G T_{\mu\nu}$. Conservation removes gauge terms and fixes the relative exchange numerator $2T_{\mu\nu}T'^{\mu\nu}-T T'$ once Newton attraction sets the normalization. In vacuum a ray along z has physical components $h_{xx}=-h_{yy},h_{xy}$ after the constraints and residual gauge transformations. Both travel at $c$. There is **zero longitudinal residue and no longitudinal wave speed**. This recovers the desired tensor response conditional on a known gravitational action.

At fixed stiffness swapping $(Q,N)=(1,2)$ and $(2,1)$ preserves mass, length, angular momentum and stress. Reversing just $N$ flips the current. A distant equal-mass nonrotating source gives equal point-limit fall to the swapped pair. If the old scalar remains, the relative correction to a Newton acceleration is $a_s a_i/(4\pi G F_s^2)$ where $F_s$ is its normalization. The swapped difference is $1.2a_s/(4\pi G F_s^2)$ with the sign set by order. A balanced source hides this effect. Removing the scalar is a separate assumption. Same-label clock redshift is now the usual metric lapse in the point limit. The [shape test](shape.md) asks what happens when internal currents can be resolved.
