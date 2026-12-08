# G72 · A finite packet can write a local mark that survives a second reading

A two-site quantum packet propagated along a 17-site open rail. A single time-independent interaction at the receiver flipped an initially blank bit when the particle crossed that bond. At the first successful bandwidth on the shorter route, 97.29% of reference launches had written the bit by G71’s first-return deadline. Given a marked first reading, the probability of a marked second reading was at least 99.91% at any chosen delay over the next .6 model time units. A later recurrence erased the mark in the unobserved apparatus.

The preparation also produced a sizable gravitational signal in the specified source model. At that bandwidth the negative and positive probes read +0.00033645 and +0.01891734 in inverse squared model time. The corresponding readings with the same energy held stationary were +0.00419822 and +0.00895626. Accounting for the motion and supporting stress changes even the direction of the correction relative to a charged idle apparatus.

## What counts as the first durable mark

G71’s initial reference click probability was .13422646 at time .59767120. G72 starts with one blank bit. At a forward or backward crossing the hopping term applies the same Pauli X to that bit. Hops elsewhere act as the identity on it. Thus a physical crossing is required to make the first mark. In the sector reached from this initial state, the bit agrees exactly with which side of the receiver the packet occupies. No time-dependent switch, scheduled write, arrival measurement or externally assigned mark label acts during propagation. The simulator still supplies the Hamiltonian, geometry, reduced action ℏ=.8 and the deadlines for checking the bit.

Let p denote the probability of finding the bit written at the G71 deadline. For each possible later delay s, consider an independent ensemble measured at the deadline and again at s. Let q(s) be the conditional probability of a second written reading. A pass requires both inf q(s)≥.99 and p inf q(s) at least the G71 target for that case. We bounded the infimum over the entire .6 interval. This is a repeat-read durability criterion on a single local record. It does not measure a distribution of first-passage times or guarantee an uninterrupted classical bit history between measurements.

For a projector P and a Hamiltonian of width W, centering H gives ||[H,[H,P]]||≤W². Hence |q″|≤(W/ℏ)² even on the state conditioned by the first reading, using the full Hamiltonian width. On a grid of spacing h=.002 the difference below a linear interpolant is bounded by (W/ℏ)²h²/8. The table uses the sampled minimum less this allowance. Direct 34-state propagation, including the bit in the Hamiltonian, agreed with the reduced-sector calculation at the deadline and selected follow-up times within 2.23×10⁻¹⁵. Finite numerical roundoff is separate from the analytic interpolation allowance.

## Primary bandwidth sweep

Set Hjj=W/2 and H(j,j+1)=−W√((j+1)(16−j))/32. The eigenvalues are 0,W/16,…,W. This is the spin-8 chain with a fixed coupling per bond at any one setting. Prepare (|0⟩+i|1⟩)/√2. Every energy mode has nonzero occupation. The local receiver is the bond entering site 3 or site 5. One balancing rail carries a second mirrored packet. Only the designated test rail is read. Each rail has occupied energy width W and mean excitation energy W/2. The pair has mean W and width 2W. Primary W changes the hopping strengths as well as the occupied width. The preloaded states, pitch .04, and common launch are inputs. [Spin-chain transfer benchmark, Christandl et al.](https://doi.org/10.1103/PhysRevLett.92.187902)

| Reference case | W per rail | Written by deadline | Conditional retention lower bound | Joint lower bound per launch |
|---|---:|---:|---:|---:|
| Short, half of G71’s whole budget per rail | .00042273 | 1.49×10⁻¹⁶% | 99.9999996% | 1.49×10⁻¹⁶% |
| Short, first width meeting the deadline rate | 8 | 16.96% | 78.20% | 13.26% |
| Short, first width passing both tests | 24 | 97.29% | 99.91% | 97.20% |
| Long, near miss | 24 | 91.62% | 97.48% | 89.31% |
| Long, first width passing both tests | 32 | 96.72% | 99.76% | 96.49% |

The same first passing grid widths, 24 and 32, applied at all four held-out G71 impulse and impedance combinations. Those combinations supply slightly different deadlines and target rates. The packet Hamiltonian has no impulse or impedance coupling of its own. Transfer across them tests tolerance to these benchmark changes. The sweep locates the first successful tested setting. It does not determine a universal threshold or the minimum for all possible packets. A disabled flip and a vacuum launch gave zero false writes. All misses remain in the denominator. The long route at W=24 is a positive response that explicitly fails the retention criterion.

Without either audit measurement the spectrum gives an exact recurrence at 2π×16ℏ/W. In the short W=24 case the apparatus returns to its initial blank state at time 3.35103. All numerical recurrence-mark probabilities were below 1.71×10⁻²⁸. A separate archival memory or an outgoing environment would change the lifetime question. In particular the receiver alone does not export an irreversible first-click history.

## Holding the hardware and mean energy fixed

A separately specified follow-up kept all couplings at the W=32 setting and kept the two-rail mean excitation energy at 32. It moved the receiver to one fixed bond entering site 9 and varied only the prepared packet within this geometry. Each packet occupies only sites 0–7 before launch, with an empty guard site. We projected a common seed onto the intersection of that spatial subspace and each of four centered spectral bands, then normalized each state. Its exact occupied widths were 20, 24, 28 and 32. The preparation changes the packet envelope and its center as well as its width. During the retention test the conditional state can occupy the entire hardware spectrum.

| Exact occupied width per rail | Deadline mark | Conditional retention lower bound | Two-read lower bound |
|---|---:|---:|---:|
| 20 | 70.11% | 98.44% | 69.02% |
| 24 | 76.17% | 98.34% | 74.90% |
| 28 | 78.69% | 98.79% | 77.74% |
| 32 | 77.58% | 92.63% | 71.86% |

All four packets exceeded G71’s reference rate. Each had a sampled retention value below .99. Widening this input band alone did not suffice for durable recording. The table uses normalized input packets. For example, an ideal projection from the common seed succeeds on just .05993% of individual width-20 preparations. The archive reports this overlap and, separately, yields per preparation attempt if both rails must be heralded. An external device that prepares these inputs deterministically would need its own implementation and cost.

## Where the preparation energy went

The physical observable is the signed relative y acceleration per unit separation of each gravity probe. The probes are at y=−2 and +2. We reused G71’s first-return acquisition windows, .12-radius apertures, .24 exposures, and its material contribution relative to bypass. The previous ideal clock rays are removed. The new rails occupy x=±(.025+.04j) at y=.25. Their mirrored launches have zero net energy current integrated over space. The field is the linearized retarded solution on 3+1 Minkowski spacetime with c=1, G=.001, signature −+++ and no incoming perturbation.

For each site use the expectation of the on-site and half adjacent bond energies. The bond contributions vanish for the prepared phase pattern; in the occupied pointer sector this gives u_i=(W_hardware/2)|ψ_i|². The companion rail is charged in full. Constant total energy and fixed center of energy allow a compact one-dimensional conserved source with point density Σu_iδ(x−x_i), current −Σ_{x_i<x}u′_i and longitudinal stress Σ_{x_i<x}(x−x_i)u″_i. Space and time derivatives cancel in both local conservation laws. We choose zero transverse stresses. The field calculation propagates these sources to each probe at retarded time. Setting the preparation to a static mass distribution isolates how much of each reading comes from carrying the energy, even before it propagates. [Retarded linearized field equations](https://cosmo.nyu.edu/yacine/teaching/GR_2018/lectures/lecture13.pdf)

| Short route, W=24, reference deadline | Negative-y signed tide | Positive-y signed tide |
|---|---:|---:|
| Material only, empty timing bench | −0.0000097291 | +0.0000212195 |
| Material and same preparation energy held stationary | +0.0041982154 | +0.0089562609 |
| Material and moving packets with support stress | +0.0003364549 | +0.0189173428 |
| Active minus stationary | −0.0038617605 | +0.0099610819 |

All values are in inverse squared model time. The active row includes 12 mean energy units on the test rail and 12 on its balancing companion. Across normalized fixed-hardware inputs with the same 32-unit total mean, both signed readings likewise changed. For occupied width 20 they were +.00430761 and +.00709588. At width 28 they were +.00604679 and +.00314968. The full packet and stress histories therefore matter to the specified gravity model.

The predictions are ensemble means on unmeasured launches. Postselection and the energy of the audit readout would define a different gravity experiment. The quantum packet and bit dynamics determine the mean site energies. Conservation plus the chosen one-dimensional longitudinal completion supplies the active stress. A real three-dimensional support can have additional conserved transverse stresses. The externally loaded packet energy is included relative to an empty bench. Preparation machinery, battery depletion at a remote source, inactive rail masses and counter fabrication are outside that comparison. A comparison against an already charged idle bench is supplied separately. The finite lattice is an effective nonrelativistic model with no exact light-cone front. Its gravity predictions are conditional first-order calculations rather than measurements or a derivation of a gravitational law.

## Reproducibility

The frozen run contains 110 mark rows, 110 signed probe rows and 501 passing numerical checks. Scientific failures such as the W=24 long-route retention miss remain in the tables. A second evaluation built the source directly from amplitudes and their time derivatives, verified continuity against neighboring bond flows, and differenced the retarded metric. In four independent signed-head comparisons the largest absolute discrepancy was 7.15×10⁻¹¹ against a 2×10⁻⁸ tolerance. Five Lean statements and three Z3 queries check pointer parity and related algebra, interpolation and probability-bound steps. These do not formally verify the complete Hamiltonian or field solver. No measured data or random sampling enter the experiment.

Run bash G72/replay.sh from a clean extraction. mark_sweep.csv, thresholds.csv and probe_predictions.csv hold all primary results. fixed_hardware_marks.csv and fixed_hardware_heads.csv report the separate constant-coupling tests. time_domain_checks.csv compares the field algorithms. The circles in G72_reference.png mark the first primary bandwidth passing both rate and retention criteria. All energy and time units are inherited model units. The next experiment is to let an outgoing carrier copy the local bit before the rail recurrence, then test both records after the original pointer has returned to blank and include the carrier and source depletion in each head prediction.
