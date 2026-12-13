# LAW-0114 • What gravitational waves can tell us that static attraction cannot

**Two fields can exert exactly the same static pull and radiate differently.** In the tested family the scalar share of that pull also sets a light delay and the relative loss of interference for two moving sources. That gives three ways to challenge the same physical assumption.

[Theory](theory.md) · [Carrier and detector](channel.md) · [Formal scope and replay](replay.md) · [Next test](next.md)

![Spherical pulse, radiated power, reversible carrier propagation and finite detector performance](summary.png)

## A prediction across three branches of physics

The proposal couples a weak, retarded gravitational field to the complete conserved stress of the source and its supports. In this restricted class the static force fixes one combination of couplings. The undetermined fraction $q$ describes a scalar mode that expands and contracts both transverse directions together. The tensor-only proposal has $q=0$. Both propagate at the speed of light by assumption.

Define $L$ as excess light travel time relative to the tensor prediction at the same static attraction. Let $B$ be the gravitational-wave power ratio for the same slow circular orbit. For quantum interference compare the negative logarithms of the two visibilities, $R_V=(-\log V_{\rm sphere})/(-\log V_{\rm plus})$. The branches differ by a spherical expansion in the first experiment and by equal and opposite deformations on two axes in the second. Their time profiles and second-moment coefficients must match.

$$
L=1-q,\qquad B=\frac{1+5L}{6},\qquad
\boxed{R_V=\frac{15(1-L)}{1+5L}} .
$$

These relations follow from the proposed response, stress conservation and an extra quantum assumption about the outgoing field. The equations are derived in [theory.md](theory.md). No radiation amplitude is fitted to the binary. The ratio removes a common quantum action scale. It cannot determine that scale.

| Scalar share of static force | Relative light delay | Circular power ratio | Ratio of interference exponents |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 |
| .00001 | .99999 | .99999167 | .00002500 |
| .01 | .99 | .99166667 | .025210 |
| .25 | .75 | .79166667 | .789474 |
| 1 | 0 | .16666667 | 15 |

**A falsifier.** An isotropic conserved pulse gives zero tensor radiation, while a shear pulse radiates. A scalar admixture can make the spherical source radiate. A differential two-arm detector alone misses a pure breathing signal. The proposed check needs a common-mode reference too. In model units a unit spherical pulse with $q=.01$ gives visibility .69063 against a quiet branch. This deliberately large rival already conflicts with the light-delay benchmark. There is no laboratory measurement of these visibilities here.

The profile matters. At $q=.25$ changing the second pulse from opposing axes to just one axis changes the ratio from .78947 to 1.875. Heating all field modes in the same way preserves the original matched ratio. An independently coupled radiation field also breaks the prediction. A successful single interference experiment could still be explained by classical phase noise.

## Comparison with measurements

These are consistency checks against known published numbers. No raw data were refit. The two-error bands below use twice the quoted uncertainty and no joint probability interpretation.

- **Light.** The [Cassini solar conjunction measurement](https://doi.org/10.1038/nature01997) gives $\gamma-1=(2.1\pm2.3)\times10^{-5}$. The model predicts $-2q$. Intersecting the quoted two-error interval with positive residues yields $0\le q\le1.25\times10^{-5}$ for this universal, unscreened response. The corresponding predicted $R_V$ is below .00003126. This is a derived target for a future matched experiment.
- **Orbital radiation.** [Kramer et al., Eq. 48](https://doi.org/10.1103/PhysRevX.11.041050) report a Double Pulsar radiation decay ratio .999963 ± .000063. At approximate eccentricity .088 the model gives $1-.83307013q$ on a fixed Kepler trajectory. Replacing just the leading emission ratio gives a conditional upper value .000196. A nuisance shift of .0001 in the predicted ratio changes the inferred edge by about .000120. Their mass inference, orbital dynamics and astrophysical corrections rely on the gravity model. Additional scalar charges, dipole emission, strong-field sensitivities and altered mass inference could invalidate this translation. This is **not** an independent limit on general scalar–tensor theories.
- **Speed.** The [GW170817 and GRB 170817A comparison](https://arxiv.org/abs/1710.05834) uses a 1.74 ± .05 second arrival offset and assumptions about emission delay and distance to give a fractional speed difference between $-3\times10^{-15}$ and $7\times10^{-16}$. Every member here has zero difference by construction. The propagation test cannot determine $q$.

The numerical calculation evaluated 2,048 orbital phases and 5,408 sky directions per refined orbit. Tensor luminosities matched the analytical Kepler prediction at eccentricities 0, .088 and .6. This validates the numerical implementation within the approximation. It adds no independent observational data.

## The detector challenge carried forward from LAW-0113

Can a local carrier implement the required mixed energy phase while two clocks hold their results? This is a separate engineered model of information transfer. It does not identify the carrier with a gravitational wave.

| Test | Finding |
|---|---|
| Two static scattering potentials | 94.05% transmission and 97.82% focus. All-output interference error .02004 exceeds .000034652 |
| Transparent midpoint branch | Its unavoidable visibility deficit alone exceeds .00136 with the chosen first scatterer. Retuning the second alone fails |
| Reciprocal unitary links on a folded path | Backtracking undoes a gate. For 128 timer steps and a 129-level envelope, interference error .00009785 fails at four flights and .00001172 passes at five |
| Unread copy of the traveling label | Outer focus at five flights falls from .99929 to .05115 in the copy diagnostic |
| Extended timer using the same energy span | A 1,024-step timer retains both signs and completes the phase with joint probability bounded below by .9457 across the three sampled routes from five through six flights |
| Cost of extending storage | Focus with 129 input levels drops to .88568. Increasing to 513 restores .99093. The target contrast loss is now only 12.5% of the original |

The main device **fails the full transfer requirement**. Storing the record longer changed the source's energy distribution. Restoring the original variance would require .00874 and .00706 in available energy including the tags, above .006 per device. The finite construction still assumes carrier preparation, routing, launch coordination and ideal energy-controlled gates. Neither the full stress of that device nor a dissipative reset has been calculated. No combined pass is claimed.

## What remains open

| Area | Present evidence and supplied scale | Next way to challenge it |
|---|---|---|
| Mechanics, waves, special and general relativity | Universal conserved source, supplied Lorentzian pole and $G,c$, weak tensor and scalar propagation | Add radiation reaction and test energy and angular momentum balance |
| Quantum systems, measurement and statistics | Linear mode displacements, supplied $\hbar$, spin timer and thermal weighting | Compare several branch histories against classical correlated noise |
| Optics, electromagnetism, atomic and molecular clocks | Traceless light response and two inherited material gaps. No Maxwell or bound-state derivation | Independently measure signed light and transition delays |
| Condensed matter, fluids and plasma | Ideal lattice and prescribed stress moment only. No fluid or plasma evolution | Include the stresses of a real elastic drive and its supports |
| Fields, particles, nuclear physics, strong and weak interactions | Universal stress postulated. No gauge-sector or nuclear calculation | Compare equal-energy sources with different binding fractions |
| Thermodynamics and records | Finite reversible storage, entropy of a specified coarse readout | Measure work and heat in a complete reset cycle |
| Astrophysics and cosmology | Fixed-orbit radiation benchmark. No compact-body evolution or cosmological expansion | Refit conservative and dissipative parameters together, then test at other ranges |
| Time and distance | Static redshift alone cannot select the wave law. Equal radar holds 8.0625 coexist with opposite launch lags | Use a local arrival record to trigger readout. Exterior time, lattice spacing and metric range remain inputs |

No T/G allocation or manuscript change. The strongest unresolved test is whether a fully accounted material source preserves the predicted radiation and interference relation when the actuator and its support are included.
