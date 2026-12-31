# Can the surviving sequence describe both matter and light?

[Main question](README.md) · [Order constraints](ordering.md) · [Direct 4 by 4 check](bridge.py) · [Results](bridge.log)

This is an exploratory construction after both failures. It combines familiar spin representations, symmetric splitting and mass mixing. Its purpose is to expose a specific obstacle to unification and leave a testable alternative. It has no empirical support over ordinary dynamics yet.

## A mismatch at zero momentum

A Lie-algebra-preserving conversion transports the same infinitesimal rotation vector. In a spin-½ representation the largest eigenvalue of a unit rotation generator is ½. In spin one it is 1. The angular geometry can agree exactly while the limiting positive slopes differ by a factor of two. A polarization constraint removing the zero mode of the vector does not fix this mismatch. An exact contact preserving every angular echo cannot also equate these free slopes per operation with the same axis gains. Universal geometry across representations needs another rule.

## A candidate rule and its price

Require the outermost propagating component in each representation to shift by one whole site per elementary gate. This imposes integer conditional routing and chooses the shortest nonzero allowed shift. The vector then has displacements −1,0,+1 and the spinor has −1,+1. Their respective generators are $J_i$ and $\sigma_i=2J_i^{(1/2)}$. This doubles the angular kick for the spinor. It also doubles the coefficient of the commutator when expressed in its own linear generators, a distinction measurable by an echo. We have introduced a physical normalization beyond Lie compatibility. The full argument does not give a single universal rotation coupling.

Use the same palindrome w with net M steps on each axis for both and period Mτ, sharing pitch and tick. Compare at the same dimensionless k by the endpoint calibration in [geometry.md](geometry.md). For matter take $\alpha_i=Z\otimes\sigma_i$, $\beta=X\otimes I$ with X and Z Pauli matrices. Let $U_0$ be the signed product of $\exp(-ik_i\alpha_i)$ including inverses as required. Put the same mass phase on either side,

$$
U_m=e^{-iM\mu\beta/2}U_0e^{-iM\mu\beta/2},\qquad \mu=mc^2\tau/\hbar.
$$

In the two chiral blocks, palindrome symmetry gives a spinor SU(2) matrix and its adjoint. Therefore $\beta U_0\beta=U_0^\dagger$. The two-by-two matrix is the spin lift of the vector word at doubled k. Its scalar part is $\cos(\theta_\gamma(2k)/2)$ near the identity. Taking the Hermitian part of $U_m$ gives the exact relation on that branch,

$$
\boxed{\cos\theta_m(k)=\cos(M\mu)\cos\left(\theta_\gamma(2k)/2\right)}.
$$

Angles are per complete word. The signed lift must be tracked through a zone crossing. No relation between masses is derived. For $0<M\mu<\pi$ the coefficient of $r^2$ in $(\theta_m/M)^2$ is $M\mu\cot(M\mu)$. The small-mass deviation is $-(M\mu)^2/3$. It is isotropic, so the four sidereal clock channels do not test it. The sign changes past $\pi/2$ and the rest state ceases to be a local minimum. Restrict the particle interpretation to small k and small rest phase.

At zero mass the spinor phase speed at k equals the vector phase speed at 2k. The leading relative phase-speed errors therefore differ by a factor of **4** for the double pass and **16** for the balanced M=12 example, wherever the leading coefficient is nonzero. These ratios are conditional on rigid unit shifts, the same word and shared timing. They are neither a consequence of general covariance nor a universal property of quantum walks. The [computed values](bridge.log) include the finite-r corrections and 336 independent matrix checks of the relation against spin-lift angles.

## A laboratory comparison with an explicit rival

Program both representations on a coherent synthetic walk. Calibrate k from real repeated paths or the imposed phase gradient, set the same low-frequency slope on an axis, measure visibility and verify the commutator response independently. The rival uses matched dispersions, so an axial calibration cannot distinguish it. Compare the positive branches of the two massless realizations on the body diagonal at $r=.1$ using the double pass. Ordinary continuum equal dispersion and the matched rival both give zero differential phase. The whole-site prediction after 1,000 completed words is −.334165 rad. This is a **model simulator test**, well outside any presently accessible Planck momentum for elementary particles.

With a common reference, quadrature readout $P(+)= (1+.8\sin\Delta)/2$ gives .36881 against .5. Among 1,000 independent valid preparations reject the equal-phase baseline at 462 or fewer plus outcomes (one-sided size .00884 or less, ideal power above .9999). The sign is set by branch order. A 1% systematic failure of phase referencing cannot be treated as shot noise. Require an independently bounded phase offset, a reversed reference and an axial null, and report all losses, restarts, ambiguous outputs and successful comparisons per launch. This calculation conditions on unbiased detection, zero residual offsets and fixed visibility. Re-evaluate thresholds for actual calibration intervals before use. A programmable detuning or a species-specific phase gradient can copy the result. Measure free dispersions and exchanged endpoint phases at other angles to test those rivals.

The test can reveal whether a proposed implementation really uses this ordering. A programmed success would not establish that Nature uses it. What remains is a local interaction that enforces the normalization while keeping the electromagnetic constraint, charge, energy and recoil consistent. A freedom to tune the two gains separately would remove the claimed unification.
