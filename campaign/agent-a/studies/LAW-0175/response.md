# Can overlaps force a signed quantum response?

**REFUTED from compatibility alone.** Three pairwise diamonds can have one common positive state yet leave the sign of a dynamical response undetermined. The [pair test](marginal/README.md) gives two orthogonal extensions at identical r=1/3. They predict probabilities $(2\pm\sqrt3)/4$ for a BC singlet after the same AB pulse. The five-control [coherence test](alphabet/README.md) also separates scalar phase mixtures from coupled quantum records. In a field theory neither a mean equation nor consistent reduced states specify an intervention algebra.

## An additional overlap law with a sharp consequence

**CONDITIONAL proposal.** Reconstruct a symmetric tidal matrix E from the acceleration of six relative arms (three axes and three bisectors) by polarization. Require its trace to vanish on every empty patch, and its flux through every closed surface in the measuring slice to vanish component by component. Shared faces cancel with opposite orientations. For smooth records this means $\mathrm{tr}\,E=0$ and $\partial_i E_{ij}=0$. These vacuum constraints cost information. A consistent scalar compression record need satisfy neither. Assume translation invariance, real fields and one isolated unit-speed massless branch obeying the wave equation. Assume the Cauchy data of *that branch* are local at coincidence, hence polynomial in spatial momentum. This excludes cancellations of nonlocal residues between branches. No rotation constraints on their polynomial coefficients are used.

**VERIFIED exact rank calculation.** Suppress overall units. Write the expectation of $i[E(t),E(0)]$ as
$$
Q(\mathbf k)\cos kt + S(\mathbf k)\sin(kt)/k,\quad k=|\mathbf k|.
$$
The transpose symmetry under pair exchange for homogeneous degree d in S is $(-1)^d$, reversed for Q. Odd polynomials have an i for reality. Vacuum positive frequency requires $S-ik Q$ positive semidefinite in the convention $e^{-ikt}$ (the sign reverses if the commutator convention reverses). Impose both trace and flux constraints as coefficient identities. [Exact integer systems](rank.py) use six input and six output components, restricting one pair and using exchange to enforce the other.

| degree | S nullity | Q nullity |
|---:|---:|---:|
|0,1,2|0|0|
|3|1|0|
|4|1|3|
|5|unscored|3|
|6|15|unscored|

**VERIFIED consequence.** The degree-three S is imaginary antisymmetric, Hermitian and traceless as a matrix on six components. Wherever nonzero it has negative and positive eigenvalues. Positivity arbitrarily near zero excludes it as the leading term. At degree four there are 315 unknowns, rank 314. The single allowed direction is exhibited by
$$
P=k^2 I-\mathbf k\mathbf k^T,\qquad C_P(B)=PBP-\tfrac12 P\,\mathrm{tr}(PB).
$$
Indeed $P^2=k^2P$, $\mathrm{tr}\,P=2k^2$, $P\mathbf k=0$. There are exactly two nonzero eigenvalues $k^4$ on the transverse traceless subspace. Removing trace allows 21 solutions at degree four, removing flux allows 90. [Ranks](rank.log). This gives the leading Einstein numerator **if nonzero at degree four**. Its magnitude, wave speed, physical coupling, field commutation as an operator identity and even that leading degree are supplied or open. For example $k^2 C_P$ is also positive and local.

**VERIFIED rivals.** With an infrared cutoff an imaginary antisymmetric helicity splitting proportional to $k^3$ can be hidden under $k^4$ for coefficient magnitude below the cutoff. For two speeds 1 and v below one, assign residues $(1\pm b k_z^2/k^2)C_P/2$ with $|b|<1$. They are positive and sum to the original S with Q=0. Yet the individual poles are anisotropic. The difference of the two retarded wave kernels divided by $k^2$ is $(v^2-1)$ times their spacetime convolution, as seen by Laplace transform. It has causal support. Locality of the sum cannot establish the single-branch premise.

## Coupling to matter and the missing scale

**CONDITIONAL transport law.** Suppose records also give a metric, and changing coordinates on a shared patch creates no impulse. At quadratic order assume a parity-even Lorentz-invariant self-adjoint two-derivative Hessian on that single metric. Its action on h has the form
$$
a p^2 h_{\mu\nu}+b(p_\mu p^\rho h_{\rho\nu}+p_\nu p^\rho h_{\rho\mu})
+c(p_\mu p_\nu h+\eta_{\mu\nu}p^\rho p^\sigma h_{\rho\sigma})
+d\,p^2\eta_{\mu\nu}h.
$$
Contract with p. Full relabeling requires $a+b=b+c=c+d=0$. This fixes the linearized Einstein operator up to scale. Volume-preserving relabeling requires only $a+b=0$, leaving trace freedom unless further constraints are imposed. This count excludes extra fields and independent connections. See [transverse diffeomorphisms](https://arxiv.org/abs/hep-th/0606019).

**VERIFIED within that completion.** Choose the same M as the entropy law and coupling $h:T/2$. For conserved sources the signed retarded bilinear in signature −+++ is
$$
{T:T'-\mathrm{tr}T\,\mathrm{tr}T'/2\over M^2[k^2-(\omega+i0)^2]} .
$$
At zero frequency the interaction energy of masses is $-m_1m_2/(8\pi M^2r)$. Use $F_i^\mu=(k_i,\omega\delta_i^a)$ and the conserved quadrupole $T=F^T B F$ of [LAW-0174](../LAW-0174/pole/README.md). Then $E=F h F^T/2$, and the numerator is $C_{\omega^2 I-\mathbf k\mathbf k^T}(B)$. Its difference from $C_P$ is divisible by $\omega^2-k^2$ and affects only contact terms. With unit axial B, off contact this gives $\partial_z^4(1/4\pi r)/(2M^2)=3/(\pi M^2r^5)$ on axis. The commutator times i is retarded minus advanced. Local differential operators preserve the wave cone for curvature and conserved matter probes, including the density and recoil pieces. This does not apply to arbitrary gravitationally dressed nonlocal operators. The sign is tested by reversing B. A classical stochastic field can copy the symmetric covariance. If its equation is driven it can also copy the mean response. Its commuting readings have zero operator commutator.

## Explicit discrete completion

**CONDITIONAL model.** Use a cubic spatial lattice and time step τ=1/2 in spacing units, with ij components offset by $(e_i+e_j)/2$. Set $K_i=2\sin(k_i/2)$, replace k by K in P and take $\cos\Omega=1-\tau^2 |K|^2/2$. For nonzero momentum choose the stationary quantum Gaussian covariance
$$
W_n={\tau C_P e^{-in\Omega}\over 2M^2\sin\Omega}.
$$
This is a Gram matrix with two positive oscillator channels. It gives $i[E_n,E_0]=\tau C_P\sin(n\Omega)/(M^2\sin\Omega)$ as a central commutator. A shared Weyl algebra with these pairings gives identical restrictions on overlapping sets. The phase of a pulse product follows by the central commutator formula. The sign depends on pulse order even at fixed covariance. Dropping the imaginary part yields the classical Gaussian rival.

**VERIFIED support.** The staggered offsets cancel all half-integer Fourier mismatches because each free index contributes one factor K or is paired by a delta. Four differences move at most two units in Manhattan distance. Each further step multiplies by $2-\tau^2|K|^2$ and subtracts the preceding value, extending support by at most one. Thus the front lies at most n+1 away, inside the graph with edge radius two per tick. A scalar matter channel using the same recurrence and a point seed also respects that graph. The graph is wider than the metric light cone. Already at one half-step separation two occurs. **REFUTED** exact relativistic silence for the lattice at nonzero spacing. The supplied continuum completion is relativistic. Neither statement derives the geometry from an arbitrary order.

**VERIFIED numerical tests.** [Periodic lattice](lattice.log) at M=1, side 17, 9824 channels, two 27-entry records sharing 15, positive 39-entry union, commutator rank 24, maximum magnitude 9. [Exact order test](orders.py) uses the zz channel on an infinite grid. Z3 generated one integer embedding for each of 407 naturally labelled orders through five events. Replay checks the stored inequalities directly, then the exact rational ordered response of all 6389 extensions. Use python orders.py --make to regenerate witnesses, which need not be identical across solvers. Only 300 embeddings show a nonzero response. The static integral at positive integer z separation n reduces to the transverse Brillouin average of $s^2e^{-n\alpha}/(4\sinh\alpha)$, $s=K_x^2+K_y^2$, $\cosh\alpha=1+s/2$, by integrating $1/(s+2-2\cos k_z)$. The ratios to the continuum for n=4,8,16,32,64 are 1.82425, 1.17756, 1.03595, 1.00865 and 1.00214, stable on 160 vs 320 nodes per axis. This is a propagating tensor algebra supplied separately from the count ensemble.
