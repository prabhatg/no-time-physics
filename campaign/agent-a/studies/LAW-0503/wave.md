# Independent physical audit of the ordered radiation word

[Protocol](gate.md) · [Independent matrix propagation](wavecheck.py) · [Output](wavecheck.log)

I received the frozen proposal and implemented the rotation product directly using real matrices and the Python standard library. No source data or sky fit enters this audit.

## A degeneracy check on a published proposal

The free walk has close precedent. See Brun and Mlodinow [Eqs. 53–55 and the following doubling prescription](https://arxiv.org/pdf/2503.05998#page=15), and Mlodinow and Brun [arXiv:2506.20136v1, p. 9](https://arxiv.org/pdf/2506.20136v1#page=9), associated with [Phys. Rev. D 112, 074513](https://doi.org/10.1103/5w6s-jr1d). The following issue concerns the cited preprint version, with no assumption about other versions.

Equations 11 and 16 of the second preprint specify $\gamma_i=\sigma_Z\otimes J_i$ and a product in written order x,y,z acting on columns. Let $k_i$ here denote the dimensionless link phases, $C_i=\cos k_i$, $S_i=\sin k_i$. Reading off the block traces in its Eq. 17 gives

$$
{\rm tr}\,U_\sigma=C_xC_y+C_yC_z+C_zC_x-\sigma S_x S_y S_z .
$$

Both blocks are proper rotations. Each has spectrum $1,e^{\pm i\theta_\sigma}$ and trace $1+2\cos\theta_\sigma$. The text before Eq. 18 assigns twofold degeneracy to the phases. That conclusion does **not** follow for the propagating modes at a common generic momentum. Set all $C_i=3/5$ and $S_i=4/5$. Then the two traces are 71/125 and 199/125. The two cosines are −27/125 and 37/125. The [independent calculation](wavecheck.log) reproduces both numbers. The difference persists for arbitrarily small nonzero kicks with three nonzero components. Equal spectra after reversing momentum do not imply degeneracy at fixed momentum.

This is an algebraic observation about the printed unitary. It does not by itself establish observable birefringence. That interpretation also requires the two branches to carry coherent circular components of the detected field, with the assigned physical momenta, couplings and propagation law.

## Signs and size

I use chronological x then y then z for the frozen word, **opposite** to the action of the printed product on columns. For $J_j=i\hat e_j\times$ and $R_j(t)=\exp(-itJ_j)$, the block is $U_\sigma=R_z(\sigma k_z)R_y(\sigma k_y)R_x(\sigma k_x)$. Its trace has a plus sign on the cubic term. The scalar part of the rotation quaternion is

$$
w_\sigma=\prod_i\cos(k_i/2)+\sigma\prod_i\sin(k_i/2).
$$

The principal rotation angle is $2\arccos |w_\sigma|$. For $r=|k|\ll1$, $n=k/r$, $N=n_x n_y n_z$, the positive-frequency branch with eigenvalue $e^{-i\theta_\sigma}$ satisfies

$$
\theta_\sigma=r-\sigma r^2 N/2+O(r^3),\qquad
v_{\sigma,\mathrm{rad}}/c=\partial_r\theta_\sigma=1-\sigma r N+O(r^2).
$$

The full group velocity is $c\nabla_k\theta_\sigma$ and need not be parallel to n. In particular, equality of phases on a nodal plane does not guarantee equality of transverse group velocities. Reversing all three operations' order flips the signed splitting. The intensity-independent magnitude of linear polarization rotation is half the accumulated differential phase in the limit of coherent circular eigenstates. With $E_*=\hbar/\tau$ and $E=E_*r$, the local leading magnitude per time is $|N|E^2/(2\hbar E_*)$. It vanishes on the coordinate planes and is largest for $|N|=1/(3\sqrt 3)$. Redshift and source evolution must be handled separately.

The script propagates basis columns, extracts the angle from the antisymmetric part and trace, and differentiates along a ray. For the positive body diagonal at $r=10^{-4}$ it gives splitting divided by $r^2$ of −.1924501 and radial speed splitting divided by cr of −.3849002. It also checks both chiralities at 125 momenta. A rival with chronological x,y,z,z,y,x spends twice the time and uses twice as many primitive shifts. Its opposite-chirality word is exactly the inverse. Its positive phases coincide to all orders and its limiting speed is unchanged. It still disperses. Imposing a fixed primitive order is a physical input.

## Constraints, reality and sources

For the classical combinations $F_\sigma=E+i\sigma cB$ the Fourier reality condition is $F_{-\sigma}(-k)=F_\sigma(k)^*$. The real rotation matrices satisfy $U_{-\sigma}(-k)=U_\sigma(k)^*$ exactly. Negative frequencies in the full classical field are then required by reality. Positive frequencies of opposite helicity at the same momentum remain independent.

The ordinary transverse plane fails to propagate exactly. At $k=(.4,.3,.2)$ and $F=(-.3,.4,0)$, the initial dot product is zero and $k\cdot U_+F=.01789218$. This precludes silently treating the finite-step model as ordinary Maxwell dynamics. Here is an exploratory, local modification of Gauss's law for the **unprojected** classical word. Define the cross product matrix of a vector D by

$$
[D_\sigma]_\times=(U_\sigma-U_\sigma^T)/(2\sigma),\qquad
D_\sigma=B_\sigma s,\qquad s=(S_x,S_y,S_z)^T,
$$

$$
2B_\sigma=\begin{pmatrix}
 C_y+C_z&-\sigma C_xS_z&0\\
 0&1+C_x C_z&\sigma S_x\\
 -\sigma C_z S_y&0&C_x+C_y
\end{pmatrix}.
$$

Then $D_\sigma^T U_\sigma=D_\sigma^T$ since D points along the rotation axis when nonzero. It approaches k at first order. The Fourier divergence $iD_\sigma^T F_\sigma$ has the right conjugation property across the two fields. Its lattice stencil has finite range. It loses rank at angles zero or π. For example at $(\pi,0,0)$ it vanishes and at $(\pi,\pi,\pi)$ the entire step is the identity, giving an extra zero-frequency crossing. This construction alone cannot remove the extra modes.

With a scaled external electric source J and update $F'_\sigma=U_\sigma F_\sigma-J_\sigma$, bare $J_\sigma=J$ generally gives different divergence changes in the two sectors, which would source a magnetic constraint error. For the test momentum and $J=(1,-2,3)$ the difference in $D_\sigma^T J$ is −.54716829. One local repair is

$$
J_\sigma=\det(B_{-\sigma})\,{\rm adj}(B_\sigma)^T J,\qquad
\rho'=\rho-i\det(B_+)\det(B_-)\,s^T J .
$$

The adjugate identity preserves $iD_\sigma^T F_\sigma=\rho$ in both sectors. The filter is a finite trigonometric polynomial and tends to identity at long wavelengths. It respects reality and preserves the integrated charge on a periodic graph. Its costs are a new current coupling, a modified continuity law and loss of sensitivity at singular momenta. The test evaluates both chiral constraints algebraically on each sampled mode. This is a source consistency check. It provides neither a gauge action for matter nor a proof of interacting quantum stability.

## Scope

Each primitive is a unitary conditional shift by one link or zero. A full word has finite reach on the graph. Its support bound allows a diagonal reach of $\sqrt3$ pitches, so the infrared speed cannot simply be declared the microscopic front bound. The free norm is conserved. Energy is a quasienergy modulo $2\pi\hbar/\tau$. A laboratory implementation needs routing, basis changes, a step controller and a support for impulse and work. A local source can excite static or negative-quasienergy components. Projecting onto positive frequencies generally introduces nonlocality through the momentum-dependent projector. The source calculation does not solve that problem.

A spin-one generator has a zero eigenvalue in every direction. Projecting out its longitudinal eigenvector changes the fiber with momentum. The full three-component representation therefore violates the elementary no-dark-mode premise. The photon application needs separate physical assumptions. A common clock, triad, pitch and coupling to ordinary detectors remain supplied. A polarization constraint tests that entire assignment.

