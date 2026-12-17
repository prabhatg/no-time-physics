# Can the tidal signal be built from the scalar ports?

**REFUTED in a restricted class.** Even allowing a preferred frame, arbitrarily many finite local derivatives and arbitrary constant tensors, independent positive free scalar fields cannot by themselves supply the massless tidal pole of linear Einstein gravity. The on-shell electric curvature amplitude needs degree two in momentum. Every polynomial of that degree with the required transverse and trace constraints vanishes. There is a stronger constraint if every scalar can also be probed.

**CONDITIONAL scope.** Take the proposed flat, translation-invariant continuum limit of the LAW-0173 scalar commutator. Supply 3+1 dimensions, metric η of signature −+++, ordinary massless wave equation, positive constant spectral residues, and a frame for measuring tides. The spectrum and state are additional assumptions when interpreting a commutator as vacuum fluctuations. We test scalar **factorization** of an isolated one-particle pole. The test does not assume a Lorentz-covariant scalar-to-tensor map. Interacting bound states, additional propagating degrees of freedom and constrained gauge algebras remain open.

## A conserved gravitational signal

**VERIFIED algebra with the Einstein response as benchmark.** Write momentum $p^\mu=(\omega,\mathbf k)$, $\sigma=\mathbf k^2$, and

$$
F_i{}^\mu=(k_i,\omega\,\delta_i{}^a),\qquad
P=F\eta F^T=\omega^2 I-\mathbf k\mathbf k^T,\qquad
C_A(Q)=AQA-\tfrac12 A\,\mathrm{tr}(AQ).
$$

A spatial quadrupole Q produces $T^{\mu\nu}=F_i{}^\mu Q_{ij} F_j{}^\nu$. It is conserved even off shell because $F p_{\rm lower}=0$. In the Fourier convention $\exp(i\mathbf k\cdot\mathbf x-i\omega t)$, the coupling $\tfrac12 T^{\mu\nu}h_{\mu\nu}$ tests $Q_{ij}E_{ij}$ with $E_{ij}=R^{(1)}_{0i0j}=(F h F^T)_{ij}/2$. At zero source the response is zero. For a spatial separation vector d the relative acceleration is $-E d$. The trace-reversed retarded metric response with reduced mass M gives

$$
E(Q)=\frac{C_P(Q)}{M^2[\sigma-(\omega+i0)^2]} .
$$

This is a local polynomial acting on the scalar retarded distribution, so it has no spacelike support. On the null cone, $C_P=\sigma^2\Pi_{\rm TT}$, with $\Pi_{\rm TT}$ the spatial transverse traceless projector. For k along z, $Q:C_P(Q)=\sigma^2[(Q_{xx}-Q_{yy})^2/2+2Q_{xy}^2]$ for real Q. Both tensor polarizations have positive residue. Trace and longitudinal inputs vanish on shell. At $\omega=0$ the axial point quadrupole $Q_{zz}=1$ gives on its axis, away from the source,

$$
E_{zz}=\frac{1}{2 M^2}\partial_z^4\frac1{4\pi r}=\frac{3}{\pi M^2 r^5}.
$$

This is the steady response to a prescribed signed multipole perturbation. A time-dependent quadrupole must include all the momentum and stress components above. Point sources idealize smeared probes. Absolute source equipment, phase references and force normalization have not been derived. Compare [Chu and Liu](https://arxiv.org/abs/1902.03294) on causal Riemann response and the distinction from a stand-alone TT metric projection.

## Why taking derivatives of physical scalars fails

**VERIFIED within the model.** Let $A_s$ be the symmetric electric amplitude of one scalar species s, normalized to unit positive scalar residue. The sum of outer products of these amplitudes must give the tidal weight $C_P/M^2$ on the shell. For any pure trace or longitudinal analyzer the sum of squared overlaps is zero, so each amplitude separately has zero trace and divergence. For any other fixed analyzer and direction, the desired weight scales as $\omega^4$ with the common scalar spectral measure removed. The largest and smallest powers in a sum of absolute squares of polynomials cannot cancel among independent positive species. Thus only degree two is possible for any nonzero amplitude, modulo wave-equation terms. This holds for exact equality on an open frequency interval. For a match only at low frequency the leading amplitude must still be of degree two.

**VERIFIED exact ranks.** Reduce symbols modulo $\omega^2-\sigma$ to a spatial polynomial plus ω times another. A symmetric tensor at homogeneous degree d has $6(d+1)^2$ independent coefficients. Impose trace and divergence for each component of the reduced polynomial. For the joint test include a second symmetric transverse traceless B for the magnetic tide, in the convention $\omega B=K E$ with $K v=\mathbf k\times v$. These signed-shell constraints test free vacuum propagation, away from contacts. The other curl relation follows as $K^2 E=-\sigma E$. The [rank code](rank.py) constructs every coefficient column with integer entries and computes exact rational ranks, with [output](rank.log).

| Degree | Electric unknowns | Electric nullity | Joint unknowns | Joint nullity |
|---:|---:|---:|---:|---:|
| 0 | 6 | 0 | 12 | 0 |
| 1 | 24 | 0 | 48 | 0 |
| 2 | 54 | 0 | 108 | 0 |
| 3 | 96 | 5 | 192 | 0 |
| 4 | 150 | 17 | 300 | 10 |
| 5 | 216 | 33 | 432 | 24 |

**VERIFIED analytical check at degree two.** The ω-linear part is $A_{ij a}k_a$. Symmetry in i,j and antisymmetry in i,a from transversality force zero by cycling indices. For the spatial quadratic part write $B_{ijab}k_a k_b$ with symmetry in each pair. The transverse constraint symmetrizes j,a,b to zero. For each four indices the three pairings sum to zero with i fixed, and the corresponding equations with j,a,b fixed imply equality under exchange of the two pairs. This leaves the six-dimensional kernel of total symmetrization from the 21 double-symmetric coefficients to the 15 quartic coefficients. All six can be written as $K U K^T$ with constant symmetric U. Indeed $\mathrm{tr}(K U K^T)=\sigma\mathrm{tr}U-\mathbf k^TU\mathbf k$ implies that the map is injective and that vanishing trace already forces U=0. Degree three admits the spatial Cotton type of operator. See [Henneaux, Hörtner and Leonard](https://arxiv.org/abs/1511.07389) for the geometric setting.

## Does nonlocal processing evade the result?

**VERIFIED post hoc extension, with additional assumptions.** Require mixed microcausality between the tidal observable and each accessible free scalar. Assume translation invariance, tempered commutators with distributional Cauchy data, and that the free scalar fields span the desired positive-energy pole. The mixed vacuum commutator solves the homogeneous wave equation in the scalar variable. Spacelike vanishing forces both initial distributions at zero time difference to be supported at the spatial origin. By the [point support theorem, §4.4](https://math.mit.edu/~dyatlov/18.155/155-notes.pdf), their spatial Fourier transforms are polynomials. The solution is therefore

$$
U(\mathbf k)\cos(|\mathbf k|t)+V(\mathbf k)\frac{\sin(|\mathbf k|t)}{|\mathbf k|}.
$$

Its amplitude relative to the scalar commutator is polynomial on shell. Positive energy isolates the positive-frequency overlap. Consequently even a spatially nonlocal linear readout cannot evade the rank obstruction while retaining all these mixed causal tests. This extension needs more than a causal self-commutator for the resulting tide.

**VERIFIED witness.** Apply $\sigma\Pi_{\rm TT}$ at each end of a collection of unit-residue scalar channels packaged as a symmetric matrix. The two-end product is exactly $\sigma^2\Pi_{\rm TT}$, agreeing with the Einstein residue. But at one end the zz-to-zz element is $(\sigma-2k_z^2+k_z^4/\sigma)/2$. The mixed equal-time commutator derivative, in the scalar convention with derivative $+\delta^3$, contains $3/(\pi r^5)$ along the axis at every r>0, apart from normalization. Thus a scalar source could be sensed spacelike. This objection would not apply if the scalar were a gauge variable unavailable to the probe.

## Positive control and discriminating observations

**CONDITIONAL competitor.** Take a symmetric matrix S of independent free scalar channels in an orthonormal symmetric basis. Supply a spatial frame, with rotations acting also on the channel labels. Set $J=\sigma I-\mathbf k\mathbf k^T$. Up to a common normalization define local electric and magnetic fields by

$$
E_4=C_J(S),\qquad B_4=\tfrac{\omega}{2}(KSJ-JSK).
$$

They obey the joint vacuum constraints, including both curls. Their linear polarizations rotate through twice the frame angle and their circular combinations have helicities ±2. The [symbolic check](response.py) tests the rotation generator and a quarter turn. The TT behavior requires transforming the channel labels, not six rotation singlets with only invariant scalar couplings. These are positive local observables. The retarded quadrupole exchange obtained from a local coupling $Q:E_4$ has numerator $C_J^2=\sigma^2 C_J$, with no inverse spatial powers. Causal support survives every derivative, up to local contacts. Its static response is polynomial in k and vanishes off source.

**VERIFIED predictions with a single matching frequency.** Fix the common amplitude at angular frequency $\omega_*$ by matching a plus analyzer on the z axis. In units $\omega_*=1$, $M=1$, with plus norm squared two divided out, [all tested frames](response.log) gave the following stripped weights for either tensor polarization. No frequency-dependent adjustment was allowed.

| Frequency | Einstein | Local degree-four rival | Rival / Einstein |
|---:|---:|---:|---:|
| 1/2 | 1/16 | 1/256 | 1/16 |
| 1 | 1 | 1 | 1 |
| 2 | 16 | 256 | 16 |

**CONDITIONAL falsifier.** Drive conserved quadrupoles with separately calibrated spectra, rotate the analyzer, measure the out-of-phase response at two frequencies and deconvolve propagation, source form factors and the common scalar shell factor. In the ideal linear model a second frequency or a separated static quadrupole already distinguishes these laws. The same-pole observation alone would not fix G. No detector or absolute gravitational calibration is claimed.

**UNRESOLVED transfer.** A constrained tensor algebra can postulate the polynomial curvature kernel directly with a free M. The rank obstruction concerns its local positive scalar realization. It does not exclude new tensor states or other matter mechanisms. There is no discrete derivative or conservation law on a fluctuating order derived here. The flat geometry, clock, frame and scalar pole normalization are inputs.

**VERIFIED replay.** Run bash replay.sh using the parent environment. The [design](protocol.md) was hashed before calculations. The first implementation used two frames with the same normal. Replaced the duplicate by a distinct direction and added a nonparallel assertion before reporting the three cases. All panel outputs were unchanged. Exact SymPy calculations and four Z3 exclusions check the algebraic scores. The mixed Cauchy argument is analytical. No finite rank test or solver proves the physical assumptions.
