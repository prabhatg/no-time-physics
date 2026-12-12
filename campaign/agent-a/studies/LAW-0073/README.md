# LAW-0073 · Matched static response and the canonical-locality gap

[Registration #220](https://github.com/prabhatg/no-time-physics/issues/220) · [Protocol freeze](https://github.com/prabhatg/no-time-physics/commit/03edc273fbbeafba1e3743573c90de086216e885) · [Frozen forecasts and quiet-event register](https://github.com/prabhatg/no-time-physics/commit/919d325ddc97d8cabf860a214523955dc9195991) · [LAW-0072 predecessor](../LAW-0072/README.md)

**The registered test passed.** All 24 pairs had the same static stiffness, total inertia, and first low-frequency correction of the odd response. All 24 nevertheless produced different signed arm signals during the quiet interval, while the center-port histories agreed exactly. The forecasts matched **10,368** synthetic clock and angle readings, with exact angular-momentum and energy balance at all **864** complete cuts. The readout traces were frozen before the independent reference was opened. The protocol registered the higher-mode split, and the reference generated exact values. All eight mixed-port trials, eight sign mirrors and eight zero controls passed. Reversing the order in which event records were presented changed none of the 72 predictions.

![Matched fixtures reveal the difference through the quiet arm response](delayed-arm.svg)

## Why the static match is exact

The two mass distributions differ only on the three mirrored inner pairs. Their changes are proportional to (3,−8,5). Each pair has the same end and center masses, spring constants, port inertias and drives. Total inertia matches because 3−8+5=0. The static shape for end angles (+1,−1) is linear in site index. The squared odd static shape at those three pairs is proportional to (9,4,1), and 27−32+5=0. Therefore the odd quasi-static inertia phi-transpose M phi also matches.

To derive the dynamic difference, eliminate the interior positions from L+tM at fixed end twists, with L the spring Laplacian and t a normalized squared spectral parameter. The quadratic boundary response begins with four times the series stiffness, then t times the quasi-static inertia. The next coefficient is −u-transpose L_interior-inverse u, where u=M_interior phi_interior. That coefficient depends on where the inertia sits. In the first pair, the three matched descriptors were 11/8, 338 and 193/2. The second dynamic coefficients were −21365/44 and −23205/44. Across all pairs the largest difference within the first three quiet marks ranged from approximately 2.22 to 27.01 microradians in the supplied synthetic conversion. The differences are exact rational results before decimal rounding.

The predictor solves the coupled tridiagonal balance in rotor momenta and bond strains. The independent evaluator evolves positions and solves a dense rational system. At each port, outgoing momentum q=2zw−p with midpoint action w. The packet-energy change is w(q−p), canceled by work on the rotor. The state includes pending inputs, emitted packets, rotor momenta and elastic strain. Meter gains and optical sign conventions carry over unchanged from LAW-0072. The registered holdout uses these two numerical realizations of the same supplied Hookean system. The significance of discarding dynamic inertia in static condensation is discussed in [Model Reduction Methods for Rotor Dynamic Analysis](https://doi.org/10.1155/2010/273716).

## The harder test across mechanics, causality, and quantum kinematics

For the isolated chain, use the rotor momenta p and strains x. The incidence matrix B fixes the canonical bracket for these variables, with blocks J=(0,−Bᵀ; B,0). Under ordinary canonical quantization the commutator matrix is iℏJ. We tested the corresponding transformation law S J Sᵀ=J exactly on eight frozen fixture selections. Each method preserved the total angular momentum.

| Update on the spring-chain Hamiltonian | Exact physical energy | Exact canonical commutators | Strictly finite local support in one step |
| --- | --- | --- | --- |
| Full-block midpoint | 8/8 | 8/8 | 0/8 |
| Two-color local energy rotations | 8/8 | 0/8 | 8/8 |
| Local kick-drift-kick | 0/8 | 8/8 | 8/8 |

The full-block midpoint makes a rational matrix inverse across the entire chain. Its first block step generated an opposite-end momentum from a unit left kick on all eight fixtures, ranging from roughly 1.50 × 10⁻¹² to 5.12 × 10⁻¹⁰ in model units. That is a property of the coarse implicit solve. Its size can be small while its support is global, so a block step fails the stipulated microscopic finite-reach test. The link-by-link energy map keeps the same quadratic energy exactly and changes canonical brackets involving adjacent links. The canonical split keeps the brackets and changes the supplied physical energy at finite pitch. These are scoped results about these three algorithms and this Hamiltonian.

### Constructive local control after scoring

A separate exact model gives each site two directional canonical wave modes and one internal mode. It applies the real orthogonal mixer (2/3)11ᵀ−I on all three local modes, identically on coordinates and momenta. A permutation streams the directional channels one edge, reflects at the ends, and holds the internal channel in place. Orthogonality preserves the excitation energy and commutators. Unit column sums preserve summed momentum. The impulse reached the last site of a nine-site chain at event eight, with exact zero support there beforehand. Lean and Z3 checked the mixer unit norm, pairwise orthogonality, sum and support identities.

That construction uses a different excitation Hamiltonian. Its homogeneous Fourier form with reciprocal directional stream multipliers has a flat eigenvalue 1 and a conjugate pair satisfying cos(ω)=−(2+cos k)/3, where k is phase advance per site and ω per event. It has extra spectral structure compared with the original spring chain. The constructive result locates the open problem precisely. Find a local canonical event model with an exactly conserved total energy whose observed sector reproduces the spring-chain boundary spectrum and rejects hidden extra modes. Extending such a construction to a gauge field also requires its local constraints.

## Cross-physics interpretation

| Domain | This checkpoint establishes | Next evidence required |
| --- | --- | --- |
| Classical mechanics and elasticity | Static and first dynamic matching can hide a measurable delayed response in a multi-mode network | Independently built equal-stiffness fixtures with measured mass and both arm traces |
| Condensed matter | A microscopic mass arrangement changes a collective response at fixed low-order material coefficients | Match a material phonon spectrum and boundary scattering with the same event rule |
| Quantum mechanics and quantum field theory | Exact canonical commutator audit and a linear canonical wave control, given the usual algebra | Positive-norm field states, quantum fluctuations and interacting dynamics under a causal event update |
| Relativity | A strict graph reach comparison and a finite-support construction | Emergence of an observer-independent causal cone and low-dispersion propagation across frames |
| Electromagnetism and plasma | Synthetic signed meters and a candidate link-wave architecture | Exact Gauss-law propagation and transverse wave modes, then consistent coupling to mobile charge |
| Gravity | Joint matter and field accounting in a material analogue | Dynamical geometry and propagating constraints with the same conserved stress-energy couplings |
| Statistical physics, fluid mechanics and thermodynamics | Eliminating stored modes leaves history dependence | Derive a measurable memory kernel, transport and fluctuation relations from the same reservoir dynamics |
| Strong and weak interactions | No sector-specific mechanism has been introduced | Symmetry representations, local gauge interactions and measured transition or scattering observables |
| Astrophysics and cosmology | No observed sky or background dynamics enter the benchmark | Transfer the field law to independent multipath, expansion and structure observations |

## Verification and preservation

Lean 4.19.0 checked the exact matched inertia moments, local torque balance, the three-node midpoint tail, the adjacent-bracket defect, and the fixed split-step energy change. Z3 4.13.3.0 checked matching, packet work and the three concrete audit obstructions, plus the orthogonal walk norms and flat-band determinant. The complete eight-fixture matrix checks, public predictions, benchmark and constructive walk were recomputed in the clean replay. The issued reference is synthetic and has no outside custodian.

Verify the ZIP checksum, extract it and run `bash LAW-0073/verify.sh` with Python 3.12.16, Matplotlib 3.10.8, Lean 4.19.0 and the system `libz3`. Set `LEAN` to the Lean executable if needed. The public package contains source, hashes, and aggregate results. It regenerates the full topologies, forecasts, benchmark, audits and score. [Replay package](../../archives/LAW-0073-replay.zip) · [Checksum](../../archives/LAW-0073-replay.sha256)
