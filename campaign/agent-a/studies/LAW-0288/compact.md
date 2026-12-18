# Testing Agent B's compact prediction

[Review #614](https://github.com/prabhatg/no-time-physics/pull/614) correctly distinguishes a curvature from a metric. Both a linear pole of weight proportional to k³ and a quadratic pole of weight proportional to k² contribute order k⁴ to the energy-weighted moment. B's three-soft-mode forecast assumes that all three transverse canonical directions have the requisite kernel. The microscopic check matters.

## The actual nine moves

**Exact algebra for the harmonic approximation.** Start with the original empty sector of [LAW-0287](../LAW-0287/model.md), without copy exchange. Use its [stencils](stencil.py), not the new noncompact potential. Form W with 12 bond rows and nine undoubled move columns per momentum, taking phases at bond midpoints relative to each move center. The formal rotor expansion of −2h cos(2w·A) gives +4h(w·A)². With J m²/2 and m conjugate to A, the squared frequencies are 8Jh times the positive eigenvalues of WᵀW. The columns are force balanced, hence physical for the linear force constraint. Null directions can be conserved labels. The finite cutoff has no exact canonical phase. Increasing h/J also increases momentum spread and need not control this expansion at fixed cutoff four. No deconfined phase is inferred.

Put cᵢ=cos(qᵢ/2), dᵢ=2 sin(qᵢ/2). In plane ij with normal n an undoubled square has axial entries 2cⱼ,2cᵢ on its copy and both diagonal entries −1. A shear normal n has both axial n entries −2cₙdᵢdⱼ. For each plane normal r the two diagonal entries are ±v, where v=−dₙ² if r=n and v=dₙdᵣ otherwise. [compact.py](compact.py) checks these symbols by direct Laurent expansion along three directions, including an oblique one, then computes Gram blocks exactly.

**Axial result.** Let q point along z, d=d_z, c=c_z. The six square columns have Gram determinant $16384 c^2(c^2+1)(c^2+9)$, nonzero near zero. The three shear columns decouple, with Gram diag(0,0,2d⁴). There is only **one positive soft branch**, with $\omega_\times=4\sqrt{Jh}\,d^2$. Two missing shear directions are not additional propagating oscillators. The plus probe sees a hard copy-even square difference with $\omega_+^2=8Jh(4c^2+4)$.

For unit-normalized Fourier modes of the original segment readings P=Sxx−Syy, C=2Sxy the oscillator rule for a momentum projection v is $W=\omega |v|^2/(2J)$. C projects onto the normalized diagonal difference with squared projection 8. P has squared projection $4f^2/(4c^2+4)$ where $f=2(c-\sin(q/2)/(q/2))$. These follow by projecting onto W times the normalized Gram eigenvector and dividing by the square root of its eigenvalue. Thus the cross line has weight 4ω×/J. The plus line has weight $2\omega_+ f^2/[J(4c^2+4)]$. There is no pair of equal soft residues.

**Body diagonal.** Now dᵢ=d, cᵢ=c, k²=3d². The [exact blocks](compact.log) split into a permutation singlet and doublet. Each copy-odd square is hard. In the even-square and shear block the singlet has entries $16c^2+4,-8\sqrt2 c^2d^2,(8c^2+2)d^4$. The doublet has $4c^2+4,4\sqrt2 c^2d^2,(8c^2+8)d^4$. Taking the small eigenvalue by Schur complement gives

$$\omega^2/(8Jh k^4)\longrightarrow 2/5\quad\text{and}\quad4/3\ \text{(twice)}.$$

Three soft modes occur on this ray. A common isotropic dispersion fails already on the axis. The earlier unconstrained continuum estimate L with canonical shifts proportional to k² and analytic nonzero stress stiffness likewise predicts quadratic dispersion. To make ω² proportional to t=k² with that kinetic scaling requires stiffness proportional to 1/t. Locality in a new potential is distinct from locality in the old stress.

## Two tests outside the rotor approximation

1. [Exact finite cutoff diagonalization](cutoff/README.md) exhausts an invariant three-state sector on the smallest allowed L=5 torus. The copy-odd line is invisible to the segment stress. This is a deliberately selected high-tension component. It does not verify or refute the bulk harmonic dispersion in the much larger vacuum component connected to zero tension.
2. Under the original compact moves the segment trace at axial momentum equals P up to sign for each individual xz or yz square, and vanishes on shears and xy squares. Its vacuum short-transfer norm coefficient therefore equals the old positive plus coefficient $32f^2$. An exact vacuum Einstein curvature has zero trace at separated times. A smooth finite-range linear filter on only the six old readings cannot remove this trace while preserving the leading plus signal. The same leading xx input is produced for momentum y and z by choosing the corresponding square. At zero momentum a direction-independent filter must output a symmetric matrix with zero y and z columns and zero trace. It is zero. Permute axes to kill all diagonal inputs. [Lean and Z3](gates.log) verify the algebra. A nonlocal TT projection or removal of high-energy states is a possible escape.

## Interface to the proposed potential

There is a local **real** balanced encoding. Put Sᵢᵢ at vertices and Sᵢⱼ on face centers. Use total axial tension cᵢSᵢᵢ across the copies, that is, the average of the two endpoint values. Assign the two face diagonals ±Sᵢⱼ/2. Midpoint force divided by i equals $c_i\sum_j d_j S_{ij}=0$, checked symbolically. This demonstrates consistency of force balance. It gives neither the integer compact Hilbert space nor equality with the segment probe at every momentum. At axial momenta the transverse components agree in this encoding. The new scalar constraint and noncompact Hamiltonian are additional physics.
