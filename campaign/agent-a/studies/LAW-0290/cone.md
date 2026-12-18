# A common characteristic cone and the cost of a curved band

## What B's bound excludes

**Lean and analytical.** [B #618](https://github.com/prabhatg/no-time-physics/pull/618) arrived during this work. Let $z=\omega^2$, $s=|k|^2$ and $z=M^2+s-\sum r_i/(m_i-z)$ with $m_i$ squared pole positions, nonnegative weights and at least one positive weight. Below all poles, [Lean](Cone.lean) proves the exact finite difference identity and strict bounds on

$$\frac{y-z}{s(y)-s(z)}=\frac{1}{1+\sum r_i/[(m_i-y)(m_i-z)]}.$$

Use secant for distinct points. The expression on the right also lies strictly between zero and one at y=z. The derivative follows by continuity. Replace the sum by a nonzero positive measure with a finite differentiated integral and a gap. Dominated differentiation gives the same result. Subtractions depending on frequency or momentum need separate control. The strict inequality need not imply distinct speeds across species with identical spectra.

There is a crucial restriction. The pole positions and weights here are independent of s. Ordinary Lorentz-invariant mass mixing of two propagating fields gives a denominator $m_i+s-z$. Diagonalizing the mass matrix gives unit slopes for both and **zero curvature**. A statement about the sign of a frequency derivative alone cannot exclude spatial mixing. The full derivative is $(1+\Pi_s)/(1-\Pi_z)$. Causality of a medium also does not follow just from the maximum of real group velocities. For example the continuous-time nearest-neighbor Green function has nonzero Taylor coefficients at arbitrary graph distances, starting at increasing orders in time.

## Stronger lowest-mode result

**Analytical, with scalar implications in Lean.** Consider a homogeneous canonically normalized positive wave system along a signed ray k,

$$D(k,\omega)=M^2+(k^2-\omega^2)I+kT+\omega C,$$

with $M^2$ real positive and T,C Hermitian imaginary antisymmetric, from single spatial and temporal derivatives. Assume a first positive spectral zero at w>0, an isolated kernel, and a stationary lowest edge $\omega(k)^2=w^2+\chi k^2+o(k^2)$ on both sides. D is positive semidefinite at that edge by continuity from frequency zero. For any unit kernel vector v at rest put $a=v^\dagger Cv$. Conjugating the matrix at rest gives another positive semidefinite matrix, so $-2wa\ge0$.

Test D on v at the moving edge. Nonnegativity for both signs forces $v^\dagger Tv=0$ and $1-\chi(1-a/(2w))\ge0$. Thus $\chi\le1$. At equality a vanishes and the conjugate rest matrix also kills v, giving Cv=0. Now $v^\dagger Dv=o(k^2)$, so matrix Cauchy–Schwarz gives $u^\dagger Dv=o(|k|)$ for every fixed test vector u. The linear term gives Tv=0. This mode has an **exact** relativistic eigenvalue along that ray. For a degenerate isolated cluster the reasoning applies to every vector of its rest kernel. A gap prevents a different branch from immediately replacing it. A nonstationary cusp is outside the hypotheses.

For a simple isolated mode the same computation by eliminating the complement gives $\chi=(1-\langle Tv,D_0^+Tv\rangle)/(1-a/(2w))$ with the inverse on the gapped complement. This extends to a real Hilbert space complexified, bounded T,C, a self-adjoint mass operator with uniform positive lower bound, a bounded complementary inverse and continuous isolated first crossing. Use the common operator domain for test vectors. Neither proof covers arbitrary many-body self-energies, continua touching the pole or higher spatial derivatives. A relativistic decoupled light field plus a **separate** lower continuum could evade a test which misses that continuum.

## Coupled candidate

**Supplied action, classical deduction.** Use signature −+++, Einstein gravity with G and Maxwell with canonical normalization. Add three real shift fields X and the kinetic line element and potential

$$d\mathcal S^2=F^2 dX^i dX^i+\left|D\Phi+\sum_i A_i\Phi\,dX^i\right|^2,\qquad
U=\frac12\Phi^T M_b^2\Phi+\frac{\lambda}{24}|\phi|^4.$$

Contract the kinetic term with $-g^{\mu\nu}/2$ and subtract U. Use F>0, λ≥0. Work initially with one real column $(\phi,B_i,C_i,D_i)$ and for charge take two columns rotated by a common SO(2) with coupling e. For each i the positive entries of $2A_i$ are $(0,B_i),(0,C_i),(B_i,D_i)$ of size one and the transpose entries are negative. The matrices commute with charge and fail to commute with each other. A local orthogonal redefinition cannot remove all three as a pure gauge. Choose $M_b^2=\operatorname{diag}(4;6,2,7\ \mathrm{per\ axis})-\sum A_i^TA_i$. The reference strain, masses and lengths are in benchmark units. [Exact row bounds](spectrum.log) are 7/4, 21/4, 3/2, 13/2 for the respective bare blocks.

The triangular frame has positive metric determinant $F^6$ everywhere. In a local normal frame the matter kinetic Hamiltonian is
$$\frac12|\pi_\Phi|^2+\frac{1}{2F^2}\sum_i(\pi_{X^i}-\pi_\Phi\cdot A_i\Phi)^2.$$
Add the nonnegative spatial squares and U. This is a statement about matter, without any local positivity claim for gravitational energy. Writing the target metric as H, the lapse-gradient term in the antisymmetrized matter bracket contracts $H^{-1}\pi$ with $H D_j\varphi$ to give the canonical momentum density $\pi\cdot D_j\varphi$ for all fields $\varphi=(X,\Phi)$. Local potential and undifferentiated lapse terms cancel. Adding Maxwell and Einstein gives the usual vector constraint modulo Gauss, as in [the parent](../LAW-0289/gravity.md). The common charge commutes with the frame. This is the classical interacting identity, with no quantum anomaly or regulator check.

The principal symbol for the scalars is $H g^{\mu\nu}\xi_\mu\xi_\nu$ since variations of the frame give at most one derivative on a perturbation. Harmonic Einstein and Lorenz Maxwell blocks have the same zero cone and no cross second derivatives. Thus smooth backgrounds preserve the common characteristic cone even at large field values. Global causal evolution requires a suitable spacetime, for example a globally hyperbolic patch. The medium still selects a rest frame. The quartic interaction, dynamical spacetime and characteristic conclusion are distinct from a UV completion.

## A different reference test

Setting all A to zero gives **metric-only harmonic** references $\Box_g X=0$. They have the same null cone (scalar factor in Lean) but their integrated charge has no particle term. At G=0 a fixed-preparation swap cannot deposit the missing momentum in them. Their separately conserved stress at nonzero G has no divergence to cancel a nonconserved matter source. By the linearized Bianchi identity, a prescribed order-$G^0$ defect $\sim k^3\ell^2$ is already inconsistent at order $G\ell^2$ in the field equation. Gravitational radiation does not repair this inconsistency. For a regular weak-field, conserved, slow isolated source the usual radiated power starts at $G\langle\dddot Q_{ij}\dddot Q_{ij}\rangle/5$ with trace-free Q, and the momentum flux is at most the power in c=1 units. It vanishes with G at fixed source history. There is no gauge-consistent radiation rate for the proposed defective source. A metric-only continuum with conserved matter has zero missing impulse. It gives up the lattice correction.

For comparison, the [parent gradient model](../LAW-0289/rods.md) has asymptotic branch speeds $\sqrt{1\pm|\gamma|\sqrt{\sum n_i^4}}$ and unmixed speed one. The widest enclosing rest-frame cone in the linear homogeneous test has speed $\sqrt{1+|\gamma|}$, since the principal spatial quadratic form for any polarization is bounded by that speed squared times the identity. Positive kinetic and gradient energy at $|\gamma|<1$ in that test and increasing frame time exclude closed future signals there. The nonlinear model fails global energy positivity. No preferred-frame rescue on general backgrounds was established. See [observations](observations.md) for the limited comparison with measured particles.
