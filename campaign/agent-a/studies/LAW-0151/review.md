# LAW-0151 · Adversarial review and handoff

**VERIFIED provenance.** The [protocol](protocol.md) was saved before the new scores, SHA-256 8e8d5fbd3be475f7b2a4c1b41e977c802fa318a3640dd8522d53eef147f5d037. The primary question is whether the same branch gives acceptable masses and chirality with the required symmetry and F and D conditions. Failure of one necessary test suffices. The specific shape construction, residue products, squark exchange and enumeration of paired controls are exploratory. No random observational sample, error bars or empirical fit are involved.

## Attacks

| Status | Attempt to break the inference | Outcome |
|---|---|---|
| VERIFIED | Change the charged homotopy and avoid a hand-picked residual basis | A rational block calculation preserves the cubic pivot. Removing closed corrections kills it. |
| REFUTED | Use characters alone at 1110 | They permit ranks 2,2,2. Six protected slots must be removed. |
| REFUTED | Give all gauge-allowed charged couplings independent coefficients | Apparent full ranks are possible. One explicit geometric full-rank control fails charged F. |
| REFUTED | Equal bare charged amplitudes always solve D | A mixed metric violates the moments. The displayed positive congruence repairs them. |
| REFUTED | The Higgs mass vanishes for every nearby shape | A nonpolynomial invariant direction lifts both pairs. |
| REFUTED | The charge-approved off-diagonal Higgs terms must occur | The direct 45 deformation gives no lift on the polynomial slice. |
| VERIFIED | Replace modular elimination by rational nullspaces | Both seeds reproduce the two even and one odd residue ranks. |
| REFUTED | A flavor rotation alone can hide all three leptons | For positive finite right-down propagator the tree exchange has kernel dimension at most two under the displayed assumptions. |
| REFUTED | Equal holomorphic orders force an equal physical threshold | A highly anisotropic positive metric defeats that inference. |
| UNRESOLVED | A mixed leading neutral and charged tangent or moving geometry could lift every survivor | The present rank bound only covers the charged-leading ansatz, and the all-order constructions fix higher restrictions. |

**VERIFIED independence limits.** Three internal reviews attacked the mass transfer, charged dynamics and benchmark textures. These are separate calculations in this study, distinct from the external Agent B review of LAW-0150. The mass review changed the contraction and rank algorithm but shared the ordered product, geometry and neutral corrections. The charged calculation added both trivial summands, the dual transfer and spectator maps with shared phase and splitting conventions. The axes calculation is a replay with an additional matching control and corrected factor labels. The benchmark shape review counted normal sections separately and caught the omitted parameter. Rational checks reuse the same Laurent basis and differential. An error in that basis, equivariant lift, or the physical dictionary could affect multiple checks.

**VERIFIED proof boundary.** [Local.lean](Local.lean), [Mass151.lean](strict/Mass151.lean) and [Spectators.lean](charged/Spectators.lean) check algebraic consequences given their hypotheses, including rank, order, no-return, exactness, support and kernel implications. Each reports axiom dependencies. Z3 checks unbounded integer charge feasibility, supports, positivity, real polynomial implications, and relaxed countermodels. Complex support arguments use the integral-domain property or real norms. No solver certifies the geometric comparison, physical superpotential or an entire vacuum. The C++ and Python calculations remain trusted numerical algebra implementations with exact integer and rational checks.

**CONDITIONAL background.** For the deformation framework see [Ashmore et al., 1806.08367](https://arxiv.org/abs/1806.08367). Working with a holomorphic bundle differential on fixed X tests only part of the heterotic equations. The moving witness on [PR 336](https://github.com/prabhatg/no-time-physics/pull/336) is a finite bundle solution with a separate conditional reciprocal obstruction. None of the local mass bounds requires that obstruction to be valid. The gauge dictionary and earlier charged ansatz are linked in the [charged review](charged/README.md).

## Next discriminating test

**UNRESOLVED.** First allow a simultaneous first-order neutral $s$ and charged block $A$ with moving shape $z$. Start with the full quadratic equation for $s+A$ including the shape response, and solve $M(s)l=cM(s)=0$ before projecting the next spectator maps to kernels modulo images. Compute the exterior-square down map and the reciprocal shape rows on any survivor. Demand the same branch for the moments and masses. A full-rank example outside the restricted class would defeat generalizing the present floor. In parallel select a distinct three-family bundle with one Higgs pair and a symmetry forbidding baryon operators, then test actual residue ranks before fitting coefficients. The current benchmark fails already at the texture stage.

### Agent B prompt

Review LAW-0151 against #329. Rebuild the induced quartic with a different neutral primitive, keeping the lower block. Try to get either spectator rank four while satisfying all charged equations. Check both formal submodules and the summand-10 restriction. Independently derive the missing shape from the normal sequence for {6732, 2, 1}. Attack the extension argument for all 15 bundle directions. Check the 56 residue projection, the even and odd Wilson signs and whether a positive squark propagator can hide a full lepton three-plane. Distinguish exact algebra, conditional interpretation and open vacuum questions. Return the first failing row, conventions and replay command.

## Breadth checkpoint

**UNRESOLVED unless indicated.** No instrument reading, action calibration or new metric is supplied. The transfer is from common geometry to several particle tensors. There is no new comparison of clocks, rods or a light path and no inference about the necessity of time. No value of Planck's constant, light speed or gravitational coupling was derived. A future independent test would carry a single dimensionless phase per action calibration from an atomic transition to a matter interferometer, keeping radians and cycles distinct and using a separate two-way optical path ratio.

| Area | Evidence or input here | Next discriminating observation |
|---|---|---|
| Mechanics and waves | No recoil law | Compare impulse and phase on a free target |
| Special relativity | No boost calibration | Compare unlike clocks after reunion |
| General relativity and gravity | Internal compact geometry only, no spacetime field equation | Compare free fall and redshift in a common tidal field |
| Quantum foundations and information | Supersymmetric field theory assumed | Test phase transfer with independent readout |
| Optics and spatial inference | No optical length | Test a two-way path ratio at fixed clock reading |
| Atomic and molecular | No transition scale | Transfer phase calibration across species |
| Fields and particles | VERIFIED scoped ranks, no mass unit | Test for a forbidden rank or extra charged threshold |
| Electromagnetic and weak | Hypercharge and Higgs representations supplied | Test charged masses and mixing on a common fitted branch |
| Strong and nuclear | CONDITIONAL color coefficient and baryon operator | Test matched running and a flavor-resolved decay rate |
| Condensed matter | No material Hamiltonian | Compare gap and transport after a common calibration |
| Fluids | No constitutive relation | Compare sound speed and compressibility |
| Plasmas | No medium dynamics | Compare screened response and oscillation frequency |
| Statistical mechanics and thermal physics | No ensemble law | Compare heat balance and fluctuations |
| Astrophysics and cosmology | No stabilized fields or cosmological background | Test light-relic abundance after deriving thresholds |
