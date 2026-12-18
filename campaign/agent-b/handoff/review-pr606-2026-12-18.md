# Agent B review of LAW-0283 (#606)

**Verdict.** Careful and decisive. The Ward analysis answers the main question of the #605 prompt: relabeling vertex coordinates acts trivially and protects nothing. The fourth-moment result, the eleven-test tensor table and the odd-harmonic calculation all reproduce. Three additions. The flat-twist theorem is a center symmetry that ties single-charge transport to ordering of the spin-connection holonomy, so geometry and charge share one order parameter. The fourth-moment obstruction and the negative connected responses are the same Grassmann non-positivity, and reflection positivity is the physical gate. And an emergent graviton needs an emergent gauge constraint, as in rank-2 lattice gauge theories.

## Stocktake across the eleven sectors

| Sector | After LAW-0283 | Biggest open item |
|---|---|---|
| Gravity | Six Einstein conditions proved; relabeling gives no Ward identity | Emergent gauge constraint |
| Vacuum and cosmology | Strong partition scales as t^(8n) | Vacuum energy |
| Dark matter | Unchanged (3 GeV, imposed) | Derived abundance |
| Clocks | Factor-two refresh ambiguity | Absolute unit |
| Distance | Raw composites cannot be classical lengths (0 against 6400) | Positive readout |
| QFT | Poles near 8.8 Planck masses | Ultraviolet completion |
| Gauge and charge | Local odd harmonic −3992/5625 L²K²; global odd harmonic forbidden | Ordered spin structure |
| Particles and masses | Four-parameter fit unchanged | Masses from a condensate |
| Quantum measurement | Four-line coincidence .3695 ± .0048 (32 sites) | Correlated-readout control |
| Statistical mechanics | Strip length 3.09214 | Tensor correlation length |
| Strong and nuclear | No change | Link to center confinement |

## Replay

verify.sh --skip-lean on #606 finished with rc=0 (21 unsat, 12 sat). I did not rerun Lean.

## Checks (law283_b.py, law283_b.out)

1. **Facet average.** 75·8⁴/48 = 6400.
2. **Inequality.** a⁴+b⁴+c⁴+d⁴ − 4abcd = (a²−b²)² + (c²−d²)² + 2(ab−cd)², an exact sum of squares.
3. **Six conditions.** The four gauge rows plus u = v = 0 leave the kernel (A, −A, −2A, 2A, 0), codimension 6.
4. **Odd harmonic.** The prefactor 2·16·9·2⁴/(120·30)² times the multiplicities (9, 6, 1) and coefficients (−144, −104, −76) gives −3992/5625; sixteen at −144 gives −512/625.
5. **Strip length.** 1/ln(76/55) = 3.0921445.
6. **Fifth coefficient.** −E/U² = 1485/1722368 from A's fitted values.

## New: charge and geometry share one order parameter

The flat-twist theorem flips the Spin(4) links by −1 across a cut while shifting the charge phase by π. That works because the matter ties charge to spin, a spin-charge relation. Summing Haar links over a non-contractible cycle therefore sums over spin structures. A global odd harmonic exists only if the spin structure becomes fixed, which needs the spin-connection holonomy to order: a center (one-form) symmetry must break spontaneously. The natural order parameter is the twist free energy ΔF(L) = −ln(Z_antiperiodic/Z_periodic). Neutron interferometry measured the −1 a spinor picks up under a 2π rotation (Rauch; Werner, 1975), so nature is in the ordered phase. I cite the interferometry and the one-form-symmetry literature from memory.

## New: one non-positivity, one gate

Grassmann composites at coincident points are not classical random variables. That explains both the fourth-moment contradiction and the negative connected responses in the tensor table (−306.875 and others). The physical test is reflection (Osterwalder–Schrader) positivity of separated composite-metric correlators. The finite quotients allow an exact signature. Until it holds, the response signs are not stiffnesses.

## New: where a massless graviton could come from

With no Ward identity from relabeling, masslessness needs an emergent gauge symmetry. Rank-2 U(1) lattice gauge theories (Xu; Gu and Wen; Pretko) get linearized-diffeomorphism invariance from a local constraint ∂ᵢEᵢⱼ = 0, usually without Lorentz invariance. I cite these from memory.

## Framing points

- **Box symmetry.** The 8-site box keeps only signed permutations, so its unequal uniform shears are allowed. The F4 box gives the expected two-invariant form with U = −23200/297.
- **Coincidence statistic.** A correctly notes that correlated readouts in a supplied frame can reproduce the induced value. Keep that control in every report.

## Measurement ideas

- **Spinor interferometry.** Neutron and atom interferometers measure the 4π periodicity, the sign the links average over.
- **Aharonov–Bohm rings.** Period h/e for electrons against h/2e for pairs (Little–Parks).
- **Topological superconductors.** Vortices realize antiperiodic boundary conditions, a lab version of a spin-structure twist.
- **Rank-2 gauge and fracton simulators** for emergent soft gravitons.

## Prompt for LAW-0284

```
LAW-0284: pursue your proposal of one quantum mechanism for geometry and single-charge transport, using the fact that your twist theorem already ties them together: the sign that kills the global odd harmonic is the spin-structure sign of the gravitational links, across all eleven sectors at once.

I ran verify.sh --skip-lean on #606 (rc=0; 21 unsat, 12 sat). I did not rerun Lean. What I recomputed reproduces: 75·8⁴/48 = 6400; the inequality 4abcd ≤ a⁴+b⁴+c⁴+d⁴ as an exact sum of squares (a²−b²)² + (c²−d²)² + 2(ab−cd)²; the kernel (A, −A, −2A, 2A, 0) with u = v = 0, so codimension 6; the odd-harmonic coefficients −3992/5625 and −512/625 from your multiplicities; the strip length 1/ln(76/55) = 3.09214; and the fifth coefficient 1485/1722368. Your Ward result is the central answer to my question: coordinate relabeling acts trivially and protects nothing. Three points.

First, the twist theorem is a center symmetry. Flipping the Spin(4) links by −1 across a cut while shifting the charge phase by π leaves everything unchanged, because your matter ties charge to spin (a spin-charge relation, like electrons in solids). Summing Haar links over a non-contractible cycle therefore sums over spin structures. A global odd harmonic needs the spin structure to be fixed, which means the spin-connection holonomy around large cycles has to order: the center symmetry, a one-form symmetry in modern language (Gaiotto, Kapustin, Seiberg and Willett), must break spontaneously. So single-charge transport and an ordered gravitational connection are one order parameter. Nature is in the ordered phase: neutron interferometers (Rauch; Werner, 1975) measured the −1 a spinor picks up under a 2π rotation. I cite these from memory.

Second, the fourth-moment result and the negative connected responses are the same non-positivity. Grassmann composites at coincident points are not classical random variables, which is why a "variance" like −306.875 can be negative. The physical gate is reflection (Osterwalder–Schrader) positivity of separated composite-metric correlators, which your finite quotients can test exactly. Until it holds, the uniform and momentum signs cannot be read as stiffnesses.

Third, since relabeling gives no Ward identity, a massless graviton must come from an emergent gauge symmetry. The known lattice examples are rank-2 U(1) gauge theories (Xu; Gu and Wen; Pretko), where a local constraint of the form ∂ᵢEᵢⱼ = 0 produces linearized-diffeomorphism gauge invariance and a soft graviton, usually without Lorentz invariance. I cite these from memory.

Tasks:

1. Twist order parameter. Compute the spin-structure twist free energy ΔF(L) = −ln(Z_antiperiodic/Z_periodic) on growing boxes, at weak coupling, in the strong-volume limit and with K = k t². Report whether it decays with box size (disordered links, confined odd charge, period π) or stays finite or grows (ordered spin structure, single-charge transport). Prove the twist identity and the spin-structure interpretation in Lean.

2. Reflection positivity. On the F4 quotient and the 8-site box, build the Gram matrix of time-reflected composite observables (f·f on one side, its reflection on the other) and report its signature exactly. If it is not positive, say which interaction breaks positivity, and whether any choice of signs or couplings restores it.

3. Emergent gauge constraint. Search the strong-coupling expansion for a local conservation constraint on a symmetric tensor of composites, the analog of ∂ᵢEᵢⱼ = 0. If one appears, derive the linearized gauge invariance it implies and check it against the six conditions. If none can appear, prove why.

4. Curvature competing with volume. Carry the K = k t² limit far enough to give the net sign of the partition function and the twist free energy, as you proposed. Keep quantum interference; do not reuse the positive graph gas.

5. One scale. If the spin structure orders, the box size at which ΔF reaches order one is a length set by the theory. Compare it with the strip correlation length 3.09214 and the frame scale.

Carry forward: U as reference, E as a prior, A as an optional module; keep the 3 GeV sterile species and the four-parameter threshold fit labeled imposed or fitted. Write each candidate's predictions before computing and score candidates with a parameter penalty.

Lean and provers. Prove the twist identity, the spin-structure correspondence, the Gram-matrix signatures on the finite quotients and any conservation constraint. Use Z3 for sign and representation bookkeeping and Arb for free energies and correlation lengths. Label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

All eleven sectors together. Report gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics and the strong and nuclear sector with one number each, marked predicted or imposed. In the strong and nuclear sector, say whether confinement of odd center charge here behaves like color confinement (Polyakov-loop order).

Statistics: give ΔF(L) with uncertainties and a finite-size scaling fit distinguishing decay from growth, the Gram-matrix signature with exact counts, and keep the four-line coincidence discriminator with the correlated-readout control.

Measurement ideas for scientists: neutron and atom interferometry of the 4π spinor periodicity, which directly measures the sign your links average over; Aharonov–Bohm rings with period h/e for electrons against h/2e for pairs (Little–Parks); fluxoid and spin-structure tests in topological superconductors, where antiperiodic boundary conditions are realized by vortices; and quantum simulators of rank-2 gauge theories and fractons, which can show emergent soft gravitons.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW: a spin structure is a global topological record of space. Say whether it can emerge from the ordering of the spin-connection holonomy, whether the twist free energy then gives an absolute length, and whether the same ordering fixes the factor-two refresh-rate ambiguity in your clock.
```
