# What local conservation buys

[Protocol](gate.md) · [Lean reductions](Work.lean) · [Exact countermodels](solver.log)

**Proposed rule.** Treat an event as a local transfer of energy and momentum across common faces. Assign the opposite sign at the receiving end. The face ledgers on a cell supply energy density $\rho$, current $j$ and symmetric flux $\sigma$. The first two continuum balance laws are $\dot\rho+\nabla\cdot j=0$ and $\dot j_i+\partial_j\sigma_{ij}=0$. For species A allow right sides $r_A,F_A$ summing to zero over each exchange. Identification of momentum density with energy current, symmetry of stress, and the conversion of a record into energy are **inputs**. A conserved record count alone only gives one continuity equation.

Work in matter units with limiting speed one, on a flat patch with a common depth interval and commuting spatial differences in the long-wave limit. The hypothesis adds a scalar balance for local curvature and a vector balance for directional momentum. These choices are stronger than conservation. Test whether they close under local evolution, without deleting a mode after solving the equations.

## Four constraints

Take a symmetric spatial strain $h$ and canonical momentum $p$. Define $L_{ij}=\partial_i\partial_j-\delta_{ij}\Delta$, $R=L:h$, and

$$
C=R-\sum_A e_A\rho_A,\qquad D_i=\partial_jp_{ij}+\sum_A d_A j_{Ai}.
$$

The assumed dynamics have no inverse spatial derivatives,

$$
\dot h=2a(p-\lambda I\,\mathrm{tr}p)+\partial_i v_j+\partial_j v_i,\qquad
\dot p=-b\,G(h)+Ln+\sum_A g_A\sigma_A.
$$

Here $a,b>0$, $v,n$ are the shift and lapse variables, and

$$
2G_{ij}=\partial_i\partial_l h_{lj}+\partial_j\partial_l h_{li}
-\Delta h_{ij}-\partial_i\partial_j\mathrm{tr}h-\delta_{ij}R.
$$

This is the familiar linear spatial Einstein operator. Its form is also fixed up to scale by a nonzero self-adjoint isotropic second-order spatial response with zero divergence and no mass term. The coefficient test is given in [the memory analysis](locality.md). In particular $\partial_jG_{ij}=0$ identically. The kinetic term in the Hamiltonian is $a[p:p-\lambda(\mathrm{tr}p)^2]$, the potential $b h:G(h)/2$, source $-\sum g_A h:\sigma_A$, and multipliers $-nC-2v\cdot D$, with no boundary flux or decay at infinity.

Direct differentiation gives

$$
\dot C=2a\nabla\cdot D+2a(2\lambda-1)\Delta\mathrm{tr}p
+\sum_A(e_A-2ad_A)\nabla\cdot j_A-\sum_A e_A r_A,
$$

$$
\dot D_i=\sum_A(g_A-d_A)\partial_j\sigma_{Aij}+\sum_A d_A F_{Ai}.
$$

A vacuum momentum $\mathrm{diag}(1,1,0)\cos kz$ has zero divergence and a Laplacian of its trace different from zero. Unless that free initial condition is banned, propagation forces $\lambda=1/2$. Independent source tests force $g_A=d_A$ and $e_A=2ad_A$. For an arbitrary transfer of momentum or energy between two species, the remaining term is proportional to their charge difference. **The leading coupling is constant on connected components of the graph of allowed exchanges.** Isolated sectors can have different charges. This proof assumes arbitrary exchanges on each edge and no compensating hidden current. Improvements such as an identically conserved double derivative still change finite-wavelength structure.

In the free linear theory the brackets among the four constraints vanish because $L$ annihilates symmetrized gradients. Their time evolution is a combination of constraints. The independent vacuum gauge changes are a spatial gradient pair $\delta h_{ij}=\partial_i\xi_j+\partial_j\xi_i$, $\delta v=\dot\xi$, and a normal change $\delta p=-L\chi$, $\delta v=a\nabla\chi$, $\delta n=-\dot\chi$. Insert them directly into the two evolution equations. For a connected universal charge the matter coupling is proportional to $h:\sigma+2v\cdot j-2an\rho$. Its variation vanishes by the two continuity equations after integration by parts. This treats conserved external sources. It does not prove brackets for dynamical quantum matter or nonlinear gravity.

## Two physical polarizations, one coefficient left free

At a nonzero wave vector along z, three momentum constraints eliminate $p_{iz}$, and spatial gauge can set $h_{iz}=0$. In vacuum $C=0$ removes $h_{xx}+h_{yy}$. The normal gauge change removes $p_{xx}+p_{yy}$. This leaves two canonical pairs, plus and cross. Their rotation law has twice the angle. There is no nonlocal projector in the evolution. Gauge fixing and allowed initial data still require constraints. Homogeneous modes, boundary charges and lattice difference zeros need separate treatment.

For $h=2\psi I$ at rest with negligible spatial stress,

$$
-4\Delta\psi=2ag\rho,\qquad n=-b\psi,\qquad
U=-an=ab\psi,\quad \gamma=\psi/U=1/(ab).
$$

Read $U$ by clock redshift and $\gamma$ by round-trip light delay at the same gravitational mass. In this convention $U=a^2bgm/(8\pi r)$ for a point source. Calibrate this strength once. The two physical waves obey $\ddot h_{\rm TT}=ab\Delta h_{\rm TT}$, so the linear speed is $\sqrt{ab}$. The example $a=1,b=4$ obeys every closure identity and is faster than the matter cone. Adjusting g restores the static attraction, while the predicted spatial delay is wrong. Cassini supplies $\gamma-1=(2.1\pm2.3)10^{-5}$. The wave-speed comparison for a constant speed is far tighter. Selecting $ab=1$ is an extra condition.

With the common infrared cone and the Lorentz-covariant pole of [0441](../LAW-0441/tensor.md), the absence of a propagating screen trace implies $2-4\alpha=0$ and hence $\alpha=1/2$. Equivalently the static ratio becomes one. The **kinetic** trace parameter $\lambda$ and the **source residue** $\alpha$ are distinct. The binary quadrupole power then has coefficient $G/(5c^5)$ at leading order with the earlier coupling assumptions. Conditional on the unchanged timing model the residuals are +0.59 and +1.06 reported errors for the double pulsar and B1913+16. Cassini gives −0.91. Each leading prediction is identical to GR, giving log likelihood ratio zero in those summaries. This does not score a new generation model with an active environment.

## Time, distance and gauge origin

One can implement face sums on [0440's growing port graph](../LAW-0440/growth.md). Its three independent commuting directions, inverse ports and seed rule are supplied. A discrete pair of equal and opposite transfers conserves weight even when arrival times change. It supplies neither a uniform clock nor the curvature constraint $C$. The inverse visit radius is asymptotically geometric in a uniform settled patch only. The spatial calculus here already uses that patch and its rotational norm. A fixed metric can reproduce the records and response exactly.

The result goes beyond contracting a field with a conserved source by isolating which kinetic parameter and interspecies equalities propagate the constraints and what remains independent. It recovers known linear gravitational structure in a restricted Hamiltonian class. A scalar continuity law also permits ordinary diffusion or the spin-one Gauss law. None forces these four canonical constraints, the spin of the exchange or Planck's constant. The strong claim that conservation alone selects gravitational gauge symmetry and a shared cone fails.

## Additional check on instantaneous exchange

Local-looking constraints can still leave an instantaneous force. Here the massless baseline permits a direct check. Work at nonzero spatial k along z with real mode contractions (or symmetrized complex bilinears). Write $u=\omega^2/k^2$, $B=ab$, $S=\mathrm{tr}\,\sigma$. With $h_{iz}=0$ and zero transverse momentum trace the constraints give
$$
t=h_{xx}+h_{yy}=2ag\rho/k^2,\quad
v_A=-2ag j_A/k^2,\quad v_z=-ag j_z/(2k^2),\quad
n=-bt/4-g(S-u\rho)/(2k^2),
$$
where A is transverse. Conservation gives $j_z^2=u\rho^2$ and $\sigma_{zz}=u\rho$. The shear numerator is
$$
\|\Lambda\sigma\|^2=\sigma:\sigma-S^2/2+u(\rho S-2j^2)+u^2\rho^2/2.
$$
The lapse, shift and spatial trace in $(h:\sigma+2v\cdot j-2an\rho)/(2ag)$ contribute
$[\rho S-2j^2+(u+B)\rho^2/2]/k^2$.
Put this over the shear denominator $Bk^2-\omega^2$ and add the shear numerator. All inverse spatial powers in the numerator cancel. The full response is
$$
\frac{\sigma:\sigma-S^2/2+B(\rho S-2j^2)+B^2\rho^2/2}{Bk^2-\omega^2}.
$$
Use the retarded prescription. At B=1 the numerator is precisely $T:T-(\mathrm{tr}T)^2/2$ in the matter metric. This verifies the silent trace for the specified external-source exchange without separately projecting the source. For general positive B the pole has its own cone. The calculation does not establish a consistent self-coupling of matter and gravity with different speeds. In particular the field energy and boosts of an interacting closed system were never included among the charges. Neither this baseline cancellation nor a vacuum dispersion calculation proves full causality of the auxiliary bath.
