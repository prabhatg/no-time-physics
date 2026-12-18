# One spectrum, two ways of implementing time

## A nearest-link field · analytical

Use a compact Wilson U(1) action $\sum_\square (1-\cos\theta_\square)/e^2$ and one **unrooted** 16-component complex site field with Grassmann action $\bar\psi D\psi$. At unit spacing

$$ D=m+i\sum_{\mu=0}^3[\gamma_\mu\sin p_\mu+\Gamma_\mu(1-\cos p_\mu+\rho)]. $$

Use eight Hermitian Clifford generators at $\rho=0$, with the same generators for nonzero ρ. Covariantize each exponential by the forward unitary shift or its adjoint. This is a flavor-basis Dirac–Kähler type construction. See [Caracciolo and Palumbo](https://arxiv.org/abs/1210.1786) for related staggered transfer matrices. Our links live directly on the site lattice used here. We make no identification with a separately gauged finer lattice.

Put $w_i=1-\cos p_i$, $H=2\sum w_i$. At zero ρ, $D^\dagger D=m^2+H$ in vacuum. There is just one zero at m=0, carrying four Dirac tastes. Both the transverse Wilson photon and the massless fermions have

$$ E=2\operatorname{asinh}\big(\sqrt{m^2+2\sum_{\rm spatial}w_i}/2\big). $$

Use m=0 for light. Subadditivity of the chord norm on the momentum torus and strict concavity of the outer function give free two-body closure for nonzero daughters, including reciprocal wraps, by the [parent's inequalities](../LAW-0294/Lattice.lean). The identity does not survive arbitrary curvature since covariant shifts need not commute.

**Chirality cost.** The product χ of the eight generators has trace zero and anticommutes with D at m=0 even with links. In a spin and taste basis $\gamma_\mu=\gamma_\mu^{(4)}\otimes1$, $\Gamma_\mu=\gamma_5^{(4)}\otimes\tau_\mu$, χ is up to sign $\gamma_5^{(4)}\otimes\tau_5$. A constant projector preserving all even products can only combine 1 and χ. Indeed the 256 ordered Clifford monomials are trace orthogonal, diagonal under conjugation by each generator pair, and only those two commute with every pair. [Exact small Gaussian-integer matrix check](tree.py) verifies the basis and commutant. Either half has rank eight, two left and two right continuum tastes. The finite-dimensional chiral index vanishes. This cannot select a single weak Weyl multiplet by that projection. Momentum-dependent projectors, altered chiral relations or boundary degrees of freedom fall outside the proof. No anomaly matching or Standard Model content follows. The four light tastes are an independent phenomenological cost.

Signed axis permutations reverse the odd components, permute the even components and allow the invariant $i\rho\sum\Gamma_\mu$. They protect an isotropic two-derivative scalar denominator in this representation at the order calculated. This is weaker than forbidding every relevant operator. At zero tilt the exact free denominator becomes $m^2+(1+\rho)H+4\rho^2$. [Quantum matching](loop.md) requires critical subtraction.

## One-step Euclidean positivity · analytical construction

On a finite spatial lattice first use temporal gauge. Let $D_s$ include mass and spatial terms at ρ=0, $H_s=\gamma_0 D_s$, $Q=i\gamma_0\Gamma_0$, $P_\pm=(1\pm Q)/2$. Then $H_s$ is Hermitian and anticommutes with Q even for spatial links, and
$\gamma_0D=H_s+Q+P_-T_+-P_+T_-$.
Use independent row $\bar\psi\gamma_0 Q$ and decompose into Q eigenspaces x,y. If C is the upper off-diagonal block of $H_s$, the slice terms and hops are

$$x^\dagger x+y^\dagger y+x^\dagger C y-y^\dagger C^\dagger x
-x^\dagger x_{\rm prev}-y^\dagger y_{\rm next}.$$

Exchange the hole variables $v=(y^\dagger)^T$, $v^\dagger=-y^T$. Grassmann reordering produces two forward coherent-state hops and the same-slice pair terms $-x^\dagger C(v^\dagger)^T-v^T C^\dagger x$. Thus the transfer is $\exp(F^\dagger)T_g\exp(F)$ with $F^\dagger=\hat x^\dagger C(\hat v^\dagger)^T$. Creation at the new slice and annihilation at the old slice reproduce those terms in the trace with antiperiodic temporal fermions. The Wilson electric kernel has positive Fourier coefficients $I_n(1/e^2)$ by the positive series and the spatial plaquettes supply equal positive factors on both sides. Restoring temporal links projects onto gauge singlets and commutes with this gauge-covariant construction. Vacuum subtraction fixes the energy origin. In a free singular mode σ the one-pair block has entries $(1+\sigma^2,\sigma;\sigma,1)$, determinant one and trace $2+\sigma^2$ with $\sigma^2=m^2+2\sum_{\rm spatial}w_i$. This gives the stated gap. This argument establishes a positive transfer for the specified action. It does not settle the older composite-metric reflection tests.

**A local tilt.** Give the four even unit generators mutual Clifford inner product r off the diagonal, orthogonal to all odd generators. The Gram eigenvalues are $1-r$ and $1+3r$ with multiplicities 3 and 1. For $0\le r<1$ the free denominator is

$$m^2+4\rho^2(1+3r)+[1+\rho(1+3r)]H
+r[(\sum w_i)^2-\sum w_i^2].$$

At ρ=0 put $X=\sum_s w_i$, $Z=\sum_s w_i^2$, $Y=\cosh E-1$. Then $Y-X=[m^2-r(X^2+Z)]/[2(1+rX)]$. Positive r lowers the massless charged branch everywhere away from zero. At tree level alone a sufficiently soft second massless daughter makes a lower-energy pair possible. Along direction n the fourth-order squared energy changes by $-r(1+\sum n_i^4)/4$. This supplies the needed sign for the loop correction.

Decompose spatial even generators along $\Gamma_0$ and perpendicular to it. The diagonal canonical factor is now $B=1+\rho(1+3r)+r\sum_s[1-(T_s+T_s^\dagger)/2]$. It is positive whenever $1+\rho(1+3r)>0$ in this range. Use $B^{-1/2}$ on rows and columns with conjugate representation on holes. This replaces C by its rescaled block, contributes a positive determinant Jacobian and puts one factor of $B^{-1/2}$ at each end of a hop. On Fock space these end factors are exterior powers of the positive map. Splitting the Jacobian equally gives the same positive sandwich with the end factors adjacent to the gauge kernel. The rescaling may extend over a spatial slice. The action still has nearest links.

**Why the parent's short improvement fails.** Replace the Wilson derivative by $\sin p+\sin^3 p/8$ as in [LAW-0294](../LAW-0294/lattice.md). At zero spatial momentum and m=0, a temporal spin eigenvalue $s=\pm1$ gives
$F_s(E)=1-\cosh E-s\sinh E(1-\sinh^2 E/8)$.
Set $x=\tanh(E/2)$. Each nonzero positive pole obeys
$2(1+sx)(1-x^2)^2=x^2$.
The ratio $x^2/[(1+sx)(1-x^2)^2]$ increases from zero to infinity on (0,1) by differentiation. The forward reflected propagator weight $-s/F_s'(E)$ is negative for both. [Arb enclosures](tree.log) give energies 1.355685 and 2.035263, weights −0.437467 and −0.076912. The simple roots persist at small positive mass. A positive transfer spectral measure cannot have these isolated negative residues. This test concerns that stencil only.

## Strict real-time support · reviewer challenge and analytical bound

Positive transfer gives continuous real-time evolution but no strict finite range. For the free canonical evolution the normalized trace of the particle and hole evolution has factor $\cos(tE(k))$. At axial $k=i\operatorname{acosh}(3+m^2/2)$ the continuation meets $E=i\pi$ with a square-root branch. Its coefficient is nonzero for real $t\ne0$ since $\sin(i\pi t)\ne0$. Finite support would give a Laurent polynomial. This does not quantify the small tail.

As a separate control, at update ratio τ=1/2 take $\theta=(k_1,k_2,k_3,2\arcsin(m/2))$ and form the Hermitian involutions $X=\sum(\gamma_i\cos\theta_i+\Gamma_i\sin\theta_i)/2$, $Y=\sum\gamma_i/2$ over four planes. The unitary XY is range one and has $\cos\Omega=\sum\cos\theta_i/4$. The [parent angular proof](../LAW-0294/lattice.md) gives vacuum closure on these bands. Direct substitutions of links spoil $X^2=1$ in flux.

**General bound.** Let an N-component unitary have form $U=B_0+\sum_{\alpha=\pm1,\pm2,\pm3} B_\alpha T_\alpha$ with fixed internal matrices and independent U(1) links on a sufficiently large grid. Unitarity for all links implies $B_\alpha^\dagger B_\beta=0$ for distinct nonzero directions by comparing independent two-edge monomials in $U^\dagger U$. The ranges are mutually orthogonal. Suppose at least h phases counted with multiplicity have the target cosine throughout the free Brillouin zone. Then all minors of size $N-h+1$ of $U+U^\dagger-2\cos\Omega\,I$ vanish as Laurent polynomials. Their highest power along axis i forces
$\operatorname{rank}(B_{+i}+B_{-i}^\dagger-I/4)\le N-h$.
Hence each opposite pair has rank sum ≥h. Adding yields **$3h\le N$**. Flux-dependent coins, multiple paths, larger steps and constraints on links are outside this argument.

**Sharp control at m=0.** Use three two-component arc pairs, with blocks
$S_i=(1/2,\sqrt3 T_i/2;\sqrt3 T_i^\dagger/2,-1/2)$
and unit column J repeating $(\sqrt3/2,1/2)^T/\sqrt3$ three times. Set $S=\oplus S_i$ and $U=S(2JJ^\dagger-I)$. Both factors are unitary for arbitrary links. In vacuum $J^\dagger SJ=(1+\sum\cos k_i)/4$. On the span of J and SJ the two columns of the walk in that basis are $(0,1)$ and $(-1,2\cos\Omega)$. Four flat modes complete the spectrum at generic k. At degeneracies use continuity. This attains h=2, N=6.

A flat +1 mode at momentum $-2q\hat x$ has y pair $(-1/2,\sqrt3/2)$ alone. A transverse y link phase with Fourier momentum $q\hat x$ and frequency $\Omega(q)$ connects it resonantly to the eigenvector $(J-e^{-i\Omega}SJ)/(\sqrt2\sin\Omega)$ at $-q\hat x$. Differentiating the off-diagonal entries of S gives transition factor $1/[8\cos^2(\Omega/2)]$ per squared complex phase amplitude, positive for $0<q<\pi/2$. [Numerical checks](tree.log) include q=.75 giving .12934. This is a driven matrix element. No occupation, spontaneous decay or dark abundance follows. The real-time update distinguishes time and has no Euclidean axis-exchange protection.
