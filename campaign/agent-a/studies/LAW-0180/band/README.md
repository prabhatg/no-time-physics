# The shared slope is real, the common speed limit fails

**Verified in the one-defect Hamiltonian with the dynamical gauge field switched off.** Both low branches have isotropic speed 1/2 in the limit at zero momentum. The fastest bare wave packet in the very same low pair has speed **1.08623035214**. The crossing sits 2.03006532862 hopping units above the true band bottom. A single global energy offset changes neither statement. A finite-speed photon cone shared by every bare material excitation fails before any dressing or recoil calculation. A different interacting cone is a separate question.

This independent internal audit used the [parent mechanism](../protocol.md) and forward-hop convention, without its numerics or implementation. [Frozen design](protocol.md) · [exact root isolation](bounds.py) · [direct spectra](spectrum.log) · [exploratory counterexample](rival.md). Use positive hopping scale J as the energy unit, ℏ/J as the duration unit and one primitive spacing as the length unit. Bloch labels and physical Hamiltonian time belong to the evaluator. Every velocity below is a group velocity or limiting slope, not an exact compact support bound on a signal or a measured velocity.

## Full internal dynamics

Write T for cyclic shift among the four internal sites, $H_0=2I-T-T^\dagger$ and $P=|0\rangle\langle0|$ for one designated corner. The Bloch matrix in the stated convention is
$$
 H=H_0\otimes I_2+P\otimes2\sum_i \sigma_i\sin k_i .
$$
Site norm and spin transport enter independently. Put $s^2=\sum_i\sin^2 k_i$. In each helicity $u=\pm2s$, write $x=E-2$. One odd orbital is dark at the contact and flat at x=0. Direct expansion gives the remaining cubic
$$
 x^3-u x^2-4x+2u=0,\qquad
 u=\frac{x(x^2-4)}{x^2-2},\qquad
 R=\frac{dE}{du}=\frac{(x^2-2)^2}{(x^2-1)^2+7}.
$$
Neither pole is a root. Each interval between poles has increasing u. By differentiating a normalized eigenpair, R also equals the contact probability. At $u=0$ the outer two roots give $R=1/4$ and the central one $R=1/2$. Consequently the slopes in a unit direction out of each of the eight nodes (every $k_i=0$ or π modulo $2\pi$) are ±1/2 on the lowest and highest pairs, ±1 on the dispersing middle pair and zero on the dark states. There is no isolated single chiral species. The signs of the linear map from momentum perturbations to spin reverse with each additional π component.

The low eigenvalues continue as
$$
 E_\pm=\pm s/2-5s^2/16+O(s^3).
$$
Indeed the two gap-2 orbitals together have contact weight 1/2 and the gap-4 orbital has 1/4. The coefficient of $u^2$ is $-(1/4)[(1/2)/2+(1/4)/4]=-5/64$. The negative-helicity radial group speed therefore exceeds 1/2 in every direction sufficiently close to zero. Projecting first drops those virtual transitions and changes this conclusion. The fully projected model gives $E_\pm=\pm s/2$ and speed at most 1/2.

## Certified maximum on the entire zone

Let $y=x^2$ and $v_i=\sin^2 k_i$. For $s>0$,
$$
 |\nabla E|^2=4R^2\left(1-\frac{\sum_i v_i^2}{\sum_i v_i}\right)\le
 F(y)=4R^2(1-u^2/12).
$$
This is sharp at every allowed y by taking $v_i=u^2/12$. At the nodes take directional limits. Admissibility $u^2\le12$ is equivalent to $P_3(y)=y^3-20y^2+64y-48\le0$ for $y\ge0$. Differentiation gives
$$
 F'(y)=-\frac{(y-2)(y^5-4y^4-20y^3-336y^2+1536y-1408)}{3(y^2-2y+8)^3}.
$$
[Exact polynomial isolation](bounds.log) gives admissible ranges from zero to 1.12013… and from 2.63844… to 16.24143…. Only one real quintic root lies inside, $y_*=8.66941474679455\ldots$. At zero F=1. At the cubic roots F=0. At the interior root, interval substitution with rational endpoints gives
$$
 1.0862303521412 < \sqrt{F(y_*)} < 1.0862303521413.
$$
The negative outer root realizes this in the lowest band, e.g. all three components about .63737139. The highest band realizes it by reflection. The largest cubic root gives the minimum energy $2-\sqrt{y_{max}}\in(-2.03006532863,-2.03006532862)$. The one-defect spectrum is bounded. Choosing zero excitation energy at the minimum is compatible with fixed defect number. It does not set a chemical potential or a gravitational baseline.

[Independent matrix checks](spectrum.py) cover all 1,728 side-12 momenta, four rays and three generic centered differences. The direct eigensolutions and cubic values agree within 1e−10. Finite differences of sorted eigenvalues are used only away from degeneracies. These numerical checks test implementation and the ordering of levels. The global bound uses algebraic isolation, not finite sampling.

## What fixes the spin and contact?

For uniform links $U_i\in SU(2)$, the plaquette condition $U_iU_jU_i^{-1}U_j^{-1}=-I$ is equivalent to anticommutation. Conjugating each link to its negative forces trace zero, hence $U_i=i\mathbf n_i\cdot\boldsymbol\sigma$ for a real unit direction. Pairwise anticommutation then forces orthogonality. Conversely in this traceless class the squared projected slope is the Gram form of the three directions divided by four. Orthogonality is necessary and sufficient for the common slope in every direction. This explains why the result survives global spin rotations. Multiplying one link direction by −1 leaves those central commutators invariant. It changes the helicity map in a fixed frame but is equivalent on the infinite lattice or even periodic lengths to shifting that momentum by π through a staggered site phase. Local spectra alone do not select a handedness.

Keeping link norm while using $i\sigma_x$ on all axes gives principal speeds $(0,0,\sqrt3/2)$. Choosing the three spin axes x, y, (x+z)/√2 gives (.270598, .5, .653281). These rivals fail the central plaquette test. Conversely the central spin commutator constrains the spin frame only. The factor 1/4 still requires the contact overlap. A new normalized rank-one contact vector $g/2+\sqrt3\,o/2$, where g is the uniform ground orbital and o the odd gap-2 orbital, has the same overlap, hopping norm, isolated spectrum, projected response and spin plaquettes. The coefficient of $s^2$ becomes −3/8. [Even-in-helicity curvature](challenge.log) separates them. This rival needs coherent access to multiple internal corners, so it lies outside the literal single-corner hypothesis.

## Compact flux and the adjoint test

Impose an external U(1) flux π through every xy plaquette by the y-link sign $(-1)^x$ and use a doubled cell in x. This is an additional phase to the spin transport. Write $a,b,c=\sin k_{x,y,z}$ respectively and τ for subcell Pauli matrices. For odd charge the hopping block becomes
$$
 2(a\tau_x\sigma_x+b\tau_z\sigma_y+c\sigma_z).
$$
The first two matrices commute because both factors anticommute separately. The third anticommutes with each. The eigenvalues are $\pm2\sqrt{(a\pm b)^2+c^2}$ with independent signs. Feeding them into the same cubic gives line nodes, for instance $a=b,c=0$. At even charge the original cones return with zone folding. At $(.31,.31,0)$ the lowest quartet at unit charge is (−.447237,0,0,.214484), versus (−.283559,−.283559,.167004,.167004) at charge two. The [isolated ring π test](../../LAW-0179/ring/README.md) was a static internal energy comparison. This experiment instead distinguishes mobile charge by spectra in a spatially repeated flux. Both require a prepared phase standard.

Take a color plaquette $C=\operatorname{diag}(e^{i\phi},e^{i\phi},e^{-2i\phi})$ and y-links $C^x$. A fundamental triplet decomposes into three Abelian spectra of weights 1,1,−2. Use normalized traces $\operatorname{tr}C/3$ and $(|\operatorname{tr}C|^2-1)/8$ for fundamental and adjoint. At π the readings are −1/3 and 0. At $2\pi/3$ the plaquette is central. The adjoint equals 1 as in zero field, but the fundamental trace is complex and the maximum sorted band change at the same marked momentum in the tripled cell is .782784003 relative to zero field with identical folding. The comparison uses the stated translation gauge and phase registration. Center blindness complements [the earlier adjoint rival](../../LAW-0178/analysis.md) which preserved simple fundamental means but changed the adjoint mean. No pair of SU(3) matrices has commutator −I because the determinant would be −1. The chosen SU(2) spin structure cannot be carried by an isolated fundamental color triplet that way. These are probes of prescribed commuting color backgrounds. The calculation supplies neither a compact dynamical color vacuum nor a confinement law.

## Verification boundary

Run `bash replay.sh` here under the parent environment. [Band.lean](Band.lean) proves eight cleared algebraic statements including the diagonal inequality identity, the derivative numerator and the flux combination. [Z3](challenge.py) checks nine exclusions and three feasible controls. [Dependencies](lean.log) and [query results](challenge.log) are retained. Neither system formalizes Bloch reduction or compact gauge dynamics. SymPy isolates the roots over rationals and checks the derivative. Matrix calculations and quoted rounded eigenvalues are numerical. All data are synthetic, with no noise or postselection.
