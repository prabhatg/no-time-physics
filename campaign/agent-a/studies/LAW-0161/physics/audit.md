# Independent physical attack · a kinetic opening and its cost

**VERIFIED scope.** Starting from LAW-0160, [design](design.md), [charge refinement](ward-extra.md) and [kinetic prediction](kinetic.md). [SymPy and Z3](audit.py) and [results](audit.log). No new worldsheet amplitude is computed. The eight [Lean statements](Kinetic.lean) check arithmetic implications. The charge arguments, geometry of the quotient and Hessian derivation are analytical.

## Where the one-unit argument survives

**VERIFIED.** For hidden interactions neutral under the rotation of visible p₁,p₂ and the hypersurface Fermi Λ, the rotation has the same index +1 regardless of hidden charges. If E·J vanishes separately in each sector and the hidden E and J interactions are independent of p₁,p₂,Λ, they can be kept on. A hidden rank drop outside X or a negative component in a target vector alone cannot absorb this index. **CONDITIONAL** Regularity and the protected FI operator dictionary then force the same vanishing as before.

**VERIFIED stronger finite-dimensional bound.** In a fixed sphere flux n, allow arbitrarily many finite charge types in a toric polynomial model. For each active ambient coordinate q the scalar line is O(q·n), hence q·n≥0. For all other chirals with scalar twist O(−1) it is O(q·n−1), hence q·n≥1. Write the two moment equations as a charge matrix times the nonnegative vector of squared norms equal to fixed levels. Any recession vector is nonnegative and in the kernel. Dotting with n forces all active extra coordinates to have zero recession component. Pairing with (1,1) excludes the remaining ambient coordinates of the bicubic. This works even if one flux component is negative. The complete polynomial moment level is closed and bounded. A geometric open subset obtained by dropping boundary points need not be compact. **REFUTED** A noncompact recession ray from an active spin-twisted scalar alone in this setting. Extra untwisted neutral bosons, other spin assignments and a different integration domain are outside the proof.

**VERIFIED stress test.** In [Bertolini–Plesser §3.2](https://arxiv.org/abs/1410.4541) use flux (−2,3) and formal levels (1,3) in their chamber. The coordinate group of charge (1,0) has no sections. The remaining active groups have charges (1,1),(0,1),(−4,−2) and squared norms x,z,p. Their equations give x=1+4p and z=2−2p. Thus 0≤p≤1 in the complete quotient. Their original ambient open condition requires z≠0 and drops the endpoint. This example distinguishes a zero-mode count and a choice of compactification. **UNRESOLVED** Whether a particular regulator reproduces the ambient open domain or its completion in that example. No revision to their physical conclusion is claimed.

**CONDITIONAL extension.** For a hidden complex with E·J=P K only off-shell, choose EΛ=−K. Here P is the hypersurface and K is bilinear in charged hidden Σ and p. The minimal visible rotation now fails. For a monad with total source and target bidegrees A,B (Σ and p have opposite charges to these) suppose the hidden middle charge sum is B−A. Give Λ weight u, visible p weight v, visible middle and coordinates weight zero. Assign hidden Σ and middle fields weight s, hidden p weight u−s. Then EΛ and all other E constraints are covariant. Scale P and the hidden J simultaneously with weight u and visible J with v. The hidden mixed gauge anomaly is −sA−(u−s)B−s(B−A)=−uB. The full condition is 3(u−v)(1,1)=uB. For B=k(1,1) with k<3 use u=3,v=3−k. The measure contributes u after the flux term cancels. For k≥3 or unequal components there is no strictly positive solution in this uniform ansatz. This is not proof of a nonzero answer. Even v=0 is usable if the visible J can stay fixed consistently. Other rotations and dual descriptions must be checked. **UNRESOLVED** A gauge-consistent hidden completion with an actual singularity or new nonzero singlet superpotential here.

## Four complex variables with a vanishing instanton superpotential

**CONDITIONAL new model.** A protected chiral superpotential test imposes no automatic zero on the real Kähler metric of a broken supersymmetry sector. In a rigid two-derivative theory use neutral chirals X₀,…,Xₙ₋₁ with W=fX₀ and f nonzero of mass dimension two. Hold other moduli fixed and take independent dimensionless local coordinates Δ,h and complex areas T₁,T₂. The first two are the actual target functions in the inherited analytic patch. Define

$$
K=K_{\rm mod}+X^\dagger Z X-\kappa (X^\dagger X)^2/M^2,\qquad
E_i=e^{-T_i},\quad a_i=E_i-\rho_i,\quad b_i=E_1E_2(\Delta,h)_i .
$$

**CONDITIONAL assumptions.** K_mod has a positive metric. Choose κ positive and M large compared to √|f|. Take n=3 and a Hermitian Z with lower two-by-two block the identity,
$$
Z_{i0}=a_i+\bar b_i,\qquad Z_{00}=1+2\,\mathrm{Re}\sum_i a_i b_i.
$$
These are holomorphic exponential powers plus conjugates, with mixed degrees carrying the target dependence. Their relative coefficients, including ρ, are supplied. No explicit instanton–anti-instanton product appears in Z. The auxiliary-field elimination generates such products. At X=0 the mixed kinetic blocks vanish. This point is stationary in X by the common phase symmetry of the rigid potential. Locally the negative quartic decreases the X metric by a positive definite order-|X|² term. The Schur complement after eliminating the positive moduli metric decreases it further, giving positive X curvature in the potential at the origin.

**VERIFIED algebra.** At X=0 the inverse metric entry yields
$$
V=|f|^2 (Z^{-1})_{00}=\frac{|f|^2}{1-\|a\|^2-\|b\|^2}.
$$
In the positive patch there is a strict minimum at E=ρ and Δ=h=0 for nonzero ρ in the exponential domain, modulo axion periods. For ρ=(1/8,1/9) the real Hessian of V/|f|² in (T₁,T₂,Δ,h) has eigenvalues 1/32 twice, 2/81 twice and 1/2592 four times. These are coordinate curvatures, not physical masses. Multiplying the Z₀₀ interference term by λ gives Hessian eigenvalues in the a,b coordinates of 2λ and 4−2λ, each four times. Thus 0<λ<2 suffices. At λ=0 an exact flat family a=−conj(b) survives with the same limiting kinetic metric and protected W.

**VERIFIED sharp lower bound.** For general positive Hermitian Z pluriharmonic in m complex coordinates, constant nonzero column F, set G=Z⁻¹, w=GF and V=F†GF. At a critical point w†Zᵢw=0 for each holomorphic derivative. The complex Hessian is
$$
V_{i\bar j}=w^\dagger(Z_i G Z_{\bar j}+Z_{\bar j} G Z_i)w .
$$
Both matrices are Gram matrices up to transposition. Each vector family Zᵢw or Zᵢ†w is orthogonal to w, giving rank at most n−1 per term. A positive definite real Hessian requires a full-rank complex Hessian, hence m≤2(n−1). For four complex variables n≥3, attained here. This does not exclude quartic minima or a different field frame or normalization that destroys pluriharmonicity.

**REFUTED exact selection from the null record alone.** Replace Δ by Δ−1/10 only in b. This preserves the same perturbative metric, the same W, pure-degree blindness and Hessian at the shifted minimum. It moves the minimum to Δ=1/10 if the patch extends that far. An arbitrarily small offset works locally. At the old point the derivative of the denominator along real Δ is 1/25920 for the stated offset. A different offset in h moves the other condition. A measurement of the mixed response of the inverse hidden metric with respect to visible shear distinguishes the rivals. An instanton count or vanishing singlet superpotential cannot.

**UNRESOLVED.** Establish the off-diagonal metric entries, the alignment of their zeros and the interference terms by a worldsheet calculation or symmetry. A change of field variables can redistribute these terms, so compare invariant scalar potentials with transformed sources. The model assumes a source of SUSY breaking. Its vacuum energy is |f|² in the rigid approximation. Gravity, radiative corrections, couplings to the remaining moduli, B−L breaking and ε, charged proton operators including QQQL and gauge threshold constraints are unsolved. No compactification producing this example has been identified.
