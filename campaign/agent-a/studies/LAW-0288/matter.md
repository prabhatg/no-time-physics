# A wave-to-force test with dynamical matter

**Proposal.** A local redistribution of matter that preserves its mass and dipole can first appear as a quadrupole. Give each independent species s a real symmetric traceless spatial oscillator Qₛ, inertia one, frequency Ωₛ>0 and all five components degenerate. The background frame, couplings and harmonic description are assumptions. For each oscillator add to the source of the same gravitational field

$$T_s=g_s\begin{pmatrix}d^TQ_s d&-\nu (Q_s d)^T\\-\nu Q_s d&\nu^2 Q_s\end{pmatrix}.$$

This source is conserved identically, even off shell. It implements a linear tidal coupling after integration by parts. It describes signed changes about a background, not a microscopic derivation of rest mass or of the stress of the oscillator itself. No self-gravitation beyond quadratic order is included.

## Stability and the measurable identity

Write $u_s=g_s/\sqrt{Z}$, $A=\sum u_s^2$, $a=\sum u_s^2/\Omega_s^2$, $t=k^2$. Integrating the constrained field against conserved sources subtracts the exchange kernel from the free oscillator inverse kernel. In a Frobenius-orthonormal basis of two tensors, two vectors and one scalar, [all 25 entries](algebra.log) reduce to diagonal helicity factors multiplying uuᵀ,

$$\frac{\nu^4}{\nu^2+t},\quad \nu^2,\quad \nu^2+t/3,$$

respectively. Keeping each tensor and its metric together gives kinetic and potential matrices

$$M=\begin{pmatrix}1&-u^T\\-u&I\end{pmatrix},\qquad
V=\operatorname{diag}(t,\Omega_1^2,\ldots,\Omega_N^2).$$

The sign of the off-diagonal block can be reversed by a field convention. Vectors and scalars have kinetic I−uuᵀ. The scalar restoring matrix is $F=\operatorname{diag}(\Omega_s^2)-tuu^T/3$. Completing squares gives strict positivity for **A<1 and ta<3** at nonzero momentum. The entire nearest-neighbor band on even boxes requires a<1/4. Saturation gives a zero mode at (π,π,π). This instability is distinct from the free conformal direction already removed.

Use two externally held density sources and define R as the positive magnitude of their static exchange divided by $1/(2Zt)$. The normalized scalar polarization has zz component √(2/3). Its mixing with an external density has magnitude $u_s/\sqrt{6Z}$ per density. Therefore

$$R=1+\frac{t}{3}u^TF^{-1}u=\frac{1}{1-ta/3}.$$

For the wave experiment use the full **static susceptibility weights** of the TT curvature lines. If the separated correlator is Σ Wᵣ exp(−ωᵣ|s|), normalize Wᵣ/ωᵣ to sum to one. Call the resulting weights pᵣ. They are not the raw line heights. A common gain cancels. Let zᵣ=t/ωᵣ², where the unperturbed t is known from the bare transfer calibration. Then

$$\boxed{\quad\sum_r p_r z_r=1,\qquad
\operatorname{Var}_p(z)=3(1-1/R).\quad}$$

**Proof.** Diagonalize the real symmetric matrix $B=tV^{-1/2}MV^{-1/2}$. Its eigenvalues are zᵣ. The normalized static response $t[(V+\nu^2 M)^{-1}]_{00}$ has partial fractions $p_r/(1+\nu^2 z_r/t)$ with pᵣ the squared metric projections. The 00 element of B is 1. The squared norm of row zero of B−I is ta, which by Parseval is exactly the variance. The static scalar problem with rescaled variables has $b_s=-\sqrt{t}u_s/\Omega_s$, $x_s=b_s R$, $3(R-1)=b^Tx$. This gives the same quantity. [Lean](Bridge.lean) proves the finite Parseval, moment and static implication through force_from_waves for arbitrary finite dimension. Field reduction and the spectral identification supply its hypotheses.

For one oscillator let x<y be the two squared frequencies. They solve $(t-x)(\Omega^2-x)-u^2x^2=0$ and likewise for y. The lower branch has $x=t-at^2+O(t^3)$. At nonzero coupling both weights are positive and

$$3(1-1/R)=\frac{(t-x)(y-t)}{xy}.$$

Thus two frequencies suffice without an intensity calibration. At t=4, Ω²=4 and u²=1/4, x=8/3 and y=8 predict R=12/11. Two species with additional (u²,Ω²)=(1/8,9) instead give R=108/97. [Arb](boxes.log) checks the first family and [exact inversion](algebra.log) the second at five test momenta. [Numerical diagonalization](spectra.log) matches static solves in 52 instances within 10⁻¹². These are internal checks without observational uncertainties. Missing lines, additive backgrounds or differential gains spoil the moment reconstruction.

## What the static change looks like

$$R/t=1/t+1/(t+3/a-12)\big|_{d^2\ \mathrm{replaced\ by}\ 12-t}.$$

Equivalently the extra term is exactly $1/(3/a-t)$. The pole at t=0 keeps its original coefficient. On an even box shifting all momenta by π maps t to 12−t. The residual in position space is the massive Green function with mass squared 3/a−12 times $(−1)^{x+y+z}$, up to the uniform subtraction $-a/(3V_{\rm box})$. This is why enhanced Fourier attraction can have alternating short-range corrections. At a=1/16 the axial exponential length in the infinite lattice is $1/\operatorname{acosh}(19)=0.27495998$ lattice steps, with an algebraic prefactor. [Seven finite grids](boxes.log) check signs and magnitudes before the uniform subtraction. This length moves with a and diverges as a approaches 1/4 from below.

## Exact rival found by independent review

For one species change T by $g b (pp^T-KI)(d^TQd)$, K=ν²+t. One extra local coefficient, no extra field. This four-derivative source is identically conserved. It couples to traces and leaves **every TT line** unchanged. [Exact contractions](algebra.py) give scalar kinetic coefficient $1-u^2+u^2b^2t^2$, static stiffness and response

$$F_b=\Omega^2-u^2t(1/3+2bt/3-b^2t^2),\qquad
R_b=1+\frac{u^2t(1+bt)^2}{3F_b}.$$

Take u²=1/4, Ω²=4, b=1/12. Completing the square gives Fᵦ≥8/3 everywhere. At t=12 the original R=4/3 becomes **2**, while the spectral variance remains 3/4. Lean and Z3 check this counterexample. The leading small-t slope survives this particular deformation. Additional scalar forces need not preserve even the Newton coefficient. The test probes minimal coupling within this class. A static measurement is indispensable.
