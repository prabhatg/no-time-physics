# What a single connection buys

[Challenge](design.md) · [Lean](Scale.lean) · [Exact contractions, Arb and Z3](match.py) · [Results](match.log)

**Independent physical audit.** A de Sitter connection packages Newton's constant and the cosmological constant into one dimensionless coefficient and one length. It leaves both the small dimensionless number and the origin of the physical length unexplained. Here Λc always denotes a cosmological constant, distinct from the spectral cutoff.

## 1. Match the signs and normalization

Use the [MacDowell–Mansouri construction](https://doi.org/10.1103/PhysRevLett.38.739) in [de Sitter Cartan form](https://arxiv.org/abs/gr-qc/0611154). Use ℏ=c=1, internal signature (−++++), orientation ε₀₁₂₃=1, coframe e, spin connection ω and a fixed positive L. A symmetry-breaking direction selects the last component. In this gauge Aᵃᵇ=ωᵃᵇ, Aᵃ⁴=eᵃ/L. The Lorentz curvature is Fᵃᵇ=Rᵃᵇ−eᵃ∧eᵇ/L² and Fᵃ⁴=Tᵃ/L, with T the torsion. The minus follows from A⁴ᵇ=−Aᵇ⁴ and positive fifth signature. Take the gravitational term

    S = −1/(4g²) ∫ εₐᵦ𝚌𝚍 Fᵃᵇ ∧ Fᶜᵈ
      = Euler term + ∫ vol [R/(g²L²) − 6/(g²L⁴)].

The projection reduces the internal symmetry to Lorentz rotations. A transforming compensator can express this covariantly. For invertible e the torsion-free bulk reduction uses εRee=2R vol and εeeee=24 vol. We neglect boundaries and hold the topological sector fixed. [Contractions](match.py) independently sum all 24 oriented permutations for both anisotropic sectional curvature and constant curvature, including the sign from the wedge. Matching +(R−2Λc)/(16πG) gives

    Λc=3/L²,       g²=16πG/L²=16πGΛc/3.

Scale.expand, matching and product check the coefficient algebra after the differential-form identities. This is a separate classical attachment. In a composite application e would be the coarse coframe. The construction presupposes it is nondegenerate, requires the symmetry reduction, and supplies an Einstein term independently of the heat trace. Counting both as the entire measured G would double count.

For a numerical calibration take [Planck 2018, table 2 and Eq. 15](https://arxiv.org/abs/1807.06209), flat base ΛCDM TT,TE,EE+lowE+lensing, and [CODATA 2022](https://physics.nist.gov/cuu/pdf/all.pdf) ℓP=1.616255(18)×10⁻³⁵ m. Use H∞=H₀√ΩΛ, L=c/H∞ and replace GΛc by ℓP²Λc. At H₀=67.36 km/s/Mpc and ΩΛ=.6847,

| Inferred quantity | Central value |
|---|---:|
| H∞ | 1.80635×10⁻¹⁸ s⁻¹ |
| L | 1.65966×10²⁶ m |
| Λc | 1.08914×10⁻⁵² m⁻² |
| ℓP²Λc | 2.84514×10⁻¹²² |
| g² | 4.76707×10⁻¹²¹ |

Independently varying the inputs by the [frozen half-widths](design.md) gives 4.6408–4.8956 in units of 10⁻¹²¹ for g² by monotonicity. The box ignores correlations. It is a sensitivity check. These numbers assume the effective cosmological constant is entirely the Cartan term and that G is the corresponding macroscopic coupling. An additional vacuum shift would break that inference.

## 2. Can the same connection carry the Standard Model?

Consider one SO(1,14) connection split by a prescribed reduction into five de Sitter and ten compact directions. This is an illustrative extension of tangent-group unification such as [Chamseddine and Mukhanov](https://arxiv.org/abs/1602.02295), who use a different parent group. The 105 generators split into 10 gravitational, 45 compact and **50 mixed**. At a block-diagonal background the gravitational projection can use the action above. The SO(10) projection can carry conventional compact Yang–Mills dynamics with positive coefficient 1/y² and the spacetime Hodge star built from e. After breaking to a subgroup containing SU(3)×SU(2)×U(1), the compact normalization and threshold running would have to match the observed couplings. A spin lift is needed for spinor representations. No symmetry-breaking mechanism, mass for the mixed sector, chiral generation or stable decoupling is derived here.

The Lorentz epsilon projection alone vanishes on the compact block. A plain Yang–Mills term for the entire noncompact algebra also fails as a universal positive kinetic term. For γ=diag(−1,1,…), the invariant vector-basis contraction on each antisymmetric generator is proportional to γᵢᵢγⱼⱼ, opposite for boosts and spatial rotations. Treating all components as ordinary unconstrained propagating gauge bosons therefore introduces negative kinetic signs. This objection does not apply directly to constrained Cartan gravity. Separate projectors evade this elementary sign test at the cost of additional physical assumptions.

In our normalization the literal identification y²=g² fails for every y² in the deliberately broad [.01,2] matching box. Independent y²=1/2 and g²=5×10⁻¹²¹ pass the box constraints. This tests a common numerical coefficient without large embedding factors, threshold jumps or running between the assigned scales. A single group does not require that ansatz after projection. Changing the two invariant weights fits the same gravitational records and changes charge. This model has no predictive low-energy gauge ratio from GΛc alone.

## 3. A thermal clock and a condensate ruler

For an ideal de Sitter invariant vacuum restricted to a static patch, use the [Gibbons–Hawking temperature](https://doi.org/10.1103/PhysRevD.15.2738) on the central geodesic. T=ℏH∞/(2πkB)=2.19591×10⁻³⁰ K. The inverse temperature expressed as time is β=ℏ/(kB T)=2π/H∞=3.47839×10¹⁸ s at the adopted calibration. In the modular convention of LAW-0280 this gives t=−βs. A particular static worldline, state, algebra and geometry have been supplied. No claim of exact thermal equilibrium in today's matter-filled universe follows.

A detector of angular frequency E samples a detailed-balance ratio exp(−2πE/H∞). At E/H∞=1 and 10 these ratios are .00186744 and 5.158×10⁻²⁸. Even ideal independent equilibrium two-level draws need 1606 and approximately 5.81×10²⁷ samples respectively for a 95% chance of one excitation. This omits preparation, finite interaction time and correlation effects. A population alone is not a ticking clock.

Suppose a condensate sets an inverse length v. The imposed vL=100 would give a ruler 1/v=L/100. Under L→rL, t→rt, β→rβ, (E,H∞,v)→(E,H∞,v)/r, G→r²G and Λc→Λc/r², every ratio, including GΛc and the Cartan connection e/L for e→re, survives. Scale.scale checks the products. At r=2 the held-out detector with **independently fixed** E equal to the original H∞ reads .00000348734. Its change exceeds .0001. The independently retained energy standard supplies the missing information. A theory could predict vL and thereby relate a microscopic ruler to a cosmological clock. Neither a condensate nor a de Sitter temperature by itself breaks the common rescaling. A fundamental metric remains admissible.

Verification uses five Lean statements, four Z3 exclusions and two satisfiable controls, exact rational contractions and 160-bit Arb for arithmetic. Run `bash replay.sh`. Geometry, thermal state and coupling normalization are analytical inputs.
