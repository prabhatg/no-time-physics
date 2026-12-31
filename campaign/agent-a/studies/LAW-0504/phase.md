# Independent audit of C · Can a collective link phase inherit the matter cone?

[Protocol](gate.md) · [Direct matrix solver](phase.py) · [Output](phase.log)

I received the frozen model and a request for an independent derivation, with no sky scores or shared solver. The response of a single gapped Dirac species can transfer its kinetic geometry to a collective photon at long wavelengths. With multiple species, **an average matter metric alone generally predicts the wrong photon propagation**. Two opposite shears provide an exact example. Independent tests of matter are essential even if polarization splitting vanishes.

## Physical premises and the pole

A local number-preserving quartic exchange can be written in terms of a complex hopping auxiliary field. With a fixed occupation constraint the local phase redundancy makes the link phase a candidate gauge connection, and the multiplier acts as a temporal component. An expectation of a gauge-dependent link is a saddle-point description in a chosen gauge. Closed fluxes, dressed charged correlators and a transverse response are the physical tests. A Hubbard–Stratonovich rewrite by itself supplies no propagating oscillator. Microscopic link exchange can conserve each site's constrained occupation. A moving gauge charge would then be a collective excitation with its compensating field or string, not a literal relocation of a bare constrained fermion.

Assume a stable unbroken deconfined phase in three spatial dimensions, a common graph coordinate chart and time standard, no background density of mobile charges, no tilt, and ordinary minimally coupled vectorlike Dirac fields with nonzero gap. These are substantial inputs. Lattice compactness admits flux defects and possible confinement. Gauge redundancy alone neither suppresses those defects nor rules out a Higgs phase. The constrained exchange still needs a calculation of its ground state, phase stiffness, Gauss constraint, physical charged excitations, stability against pairing and extra nodes. See [Hermele, Fisher and Balents](https://arxiv.org/abs/cond-mat/0305401) for a different three-dimensional spin model with a deconfined regime and [a fermionic spin-liquid construction](https://arxiv.org/abs/2312.03106) for related mean-field context.

In a common species metric the matter loop has a transverse Ward identity. A local quadratic action with positive finite coefficient Z gives, after gauge fixing, a transverse propagator proportional to $1/[Z(\omega^2-\mathbf k^T G\mathbf k)]$. The residue in this variable is $1/Z$. For a unit-charge four-component Dirac field, with charge in the connection, the one-loop leading logarithm in the inverse coupling is $\ln(\Lambda^2/m^2)/(12\pi^2)$ in natural units. A finite positive kinetic term is a matching condition on the full theory. The logarithmic approximation needs a large interval of Dirac behavior and covariant regularization within each species. Without it, or if the coupling at the matching boundary is strong, finite terms can matter. In the massless one-loop limit the illustrative response $1/[Q^2\ln(\Lambda^2/Q^2)]$ has zero residue in the limit $Q^2\to0^+$ at fixed field normalization. Simply substituting a cut-dependent logarithm as a finite Maxwell coefficient there would miss the threshold. Neither observation is a theorem of confinement or of the absence of all radiation in a massless theory.

## Computing both tensors

Let the matter energy obey $E_i^2=m_i^2+\mathbf p^T G_i\mathbf p$ with $G_i=W_i^T W_i$ positive definite. This convention puts G on **momenta**. Rescaling spatial momenta by $W_i$ costs the measure $1/\sqrt{\det G_i}$. Minimal coupling maps the electric field to $W_i\mathbf E$ and the magnetic field to $(\det W_i)W_i^{-T}\mathbf B$, since magnetic flux is a two-form. The second map can be computed by taking cross products of pairs of columns. The resulting two-derivative action and coefficients are

$$
\mathcal L_{\rm eff}=\tfrac12\mathbf E^T\epsilon\mathbf E-\tfrac12\mathbf B^T H\mathbf B,\qquad
\epsilon=\sum_i p_iG_i,\quad H=\sum_i p_i\,\mathrm{adj}(G_i),\quad
p_i=\frac{w_i}{\sqrt{\det G_i}} .
$$

Here H denotes inverse permeability. The $w_i$ are positive scalar loop weights including squared charges and logarithms. Opposite charges do not cancel. A common normalization drops out of speeds but affects force and pole residue. We exclude magnetoelectric terms and additional quadratic matching operators for now. For background see [Drummond on bimetric QED, especially §§7–8](https://arxiv.org/abs/1603.09211). We do not assume a dynamical gravitational metric.

For unit wave normal n, set $C_n u=n\times u$. Source-free modes solve

$$C_n^T H C_n\,e=v^2\epsilon e,\qquad n^T\epsilon e=0.$$

The zero generalized eigenvalue is longitudinal. Positive definite tensors give two positive propagating eigenvalues. Taking $u=\epsilon^{1/2}n$, the whitened wave matrix is
$C_u^T(\epsilon^{1/2}H\epsilon^{1/2}) C_u/\det\epsilon$.
If there is a single metric G this gives two copies of $v^2=n^T G n$, independent of positive scalar weights. The velocities are low-frequency phase speeds in a derivative expansion. A finite-range update's strict causal front and the group direction at nonzero momentum are separate questions.

## Opposite shears leave a variance

Put $S=XY^T+YX^T$ in an orthonormal triad X,Y,Z. Let $G_i=I+s_iS$ with $|s_i|<1$. Normalize the $p_i$ to sum to one, and call the weighted first and second moments a and b. Direct inversion gives

$$
\epsilon=I+aS,\qquad H=I-aS-b ZZ^T,\qquad
\epsilon H=\mathrm{diag}(1-a^2,1-a^2,1-b).
$$

The two modes obey

$$
v_f^2=n^T\epsilon n,\qquad
v_s^2=n_Z^2+\frac{1-b}{1-a^2}(v_f^2-n_Z^2).
$$

The squared splitting is the shear **variance** $b-a^2$ times $(v_f^2-n_Z^2)/(1-a^2)$. This includes unequal weights. For the frozen equal opposite pair,

$$
v_f=1,\qquad v_s=\sqrt{1-s^2(1-n_Z^2)},\qquad
v_f-v_s=\frac{s^2(1-n_Z^2)}{1+v_s}.
$$

The slow electric field lies along $Z\times n$ away from the axis. The modes are linearly polarized. A linearly polarized beam launched in either eigenmode need not lose polarization even over a wide band. The relative phase between components at fixed frequency is proportional to $1/v_s-1/v_f$, not a universal rotation of the linear angle as in circular birefringence. Unknown source polarization, circular conversion and axis alignment must be included.

In the [Kostelecký–Mewes convention, Eqs. 4–7](https://arxiv.org/abs/hep-ph/0205211), remove the overall normalization by multiplying both displayed equal-pair tensors by $t=6/(6-s^2)$ so that the trace of their sum is six. Then $\widetilde\kappa_{e+}=t\,s^2(I/3-ZZ^T)/2$, its Frobenius norm is $t\,s^2/\sqrt6$, and $\widetilde\kappa_{o-}=0$. There are also parity-even nonbirefringent coefficients. The leading maximum half split is $s^2/4$. The [log](phase.log) evaluates it without subtracting two almost equal unit speeds. This test is distinct from a dimension-five circular polarization bound.

## What a null measurement cannot establish

For arbitrary positive tensors, polarization degeneracy in every direction is equivalent to $\epsilon^{1/2} H\epsilon^{1/2}$ being scalar. Necessity follows by choosing u along each of its principal axes and comparing the other two eigenvalues. For **two** species, a common coordinate change whitens the first momentum form to I and diagonalizes the other with positive relative eigenvalues $\lambda_i$. The determinant factors change the two positive weights but leave both products in each term consistently normalized. Differences between principal values of $\epsilon H$ are

$$
p_1p_2(\lambda_i-\lambda_j)(1-\lambda_k),\qquad i,j,k\ \text{distinct}.
$$

Thus degeneracy occurs exactly when the forms are proportional or at least two relative eigenvalues equal one. The second case is a rank-at-most-one difference. For equal scalar loop weights and $G_2=\mathrm{diag}(4,1,1)$ the two matter speeds on X are 1 and 2. Both photon modes travel at $\sqrt2$ there. With more species, summing six equal shears, both signs on XY, YZ and ZX, yields isotropic photons of speed $\sqrt{1-s^2/3}$ while each material cone remains anisotropic. These examples obey the **no extra kinetic term** calculation. Independent species and direction readouts remain necessary.

An even stronger calibration rival keeps the two electronlike dispersions, the full electric response and both photon speeds on Z unchanged. A positive local magnetic matching term adding $b ZZ^T$ to the equal-pair H restores photon speed one everywhere. A bare term is outside the protocol, but a finite spatial plaquette contribution from high-energy modes is allowed by gauge symmetry even when its microscopic bare coefficient vanishes. A conserved current ensures transversality, not its coefficient. A complete exchange calculation must exclude or predict that term. Static magnetic response and off-axis pulse propagation are useful discriminators.

## Operational limits and checks

A closed emission transfers gauge charge consistently and exchanges total character momentum with matter, the lattice and any recoil support, modulo reciprocal vectors in a periodic chart. A gapped isolated free charge at sub-threshold speed cannot emit a real photon and remain on shell without another energy or momentum source. At high enough momentum a faster material sector might instead radiate into a slower branch. Production kinematics, high-momentum dispersion and stability are not inferred here. The coordinate triad, frequency calibration, common detector response and mapping of the collective phase to measured light remain supplied. No vacuum-particle identification follows from a medium alone.

[phase.py](phase.py) builds the loop tensors from velocity maps and wedge products, solves the full generalized Maxwell problem by Cholesky reduction and checks transverse constraints, including directions on the nodes. It compares 992 positive modes against the analytic formulas at absolute tolerance $10^{-10}$, and the two-species degeneracy criterion against 125 diagonal cases. Seventeen have no splitting. Large test shears exercise the algebra. The Planck ratios use rationalized small differences and are not resolved by matrix diagonalization in double precision.
