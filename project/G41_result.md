# G41 · Can the same exchange generate a clock fringe and an absorption line?
Private research checkpoint · 7 December 2026

**Yes, in a finite autonomous quantum model.** A finite emitter, a radiation mode and a recoiling absorber evolved under one time-independent Hamiltonian. Two preparations of that same coupled system generated a material interference fringe and a transfer resonance. We used the reduced Planck constant as the energy-to-phase conversion, calibrated it once on reference material A, and transferred it to two held-out transitions of B. A pump phase that escaped both target measurements became visible on reading the pump itself.

A separate exact argument gives a condition under which one common conversion is necessary. On a connected tree of exchange states, if the complete mechanical Hamiltonian is specified, a phase generator on those same contacts that conserves its energy for every state must equal a common multiple of that Hamiltonian plus a constant. This is a conditional constraint on the generator. The numerical value of the common multiple, a common phase reference between disconnected sectors, the physical clock, and a dynamical gravitational source remain open.

## Calibration and observations

In G40 the line profile and free material phase were prescribed separately. G41 replaces those two ingredients with amplitudes propagated by the same finite generator. The simulated action in the forward equation is κ=.8 in mechanical energy × clock-time units. It plays the role of ℏ, the action per radian; h=2πℏ is action per cycle. A fresh, isolated A Ramsey scan used 81 endpoints and two million shots per quadrature per endpoint. Its independent rate fit gave **κ̂=.800002119 ± .000011773** (one binomial-model standard error, with ideal mechanical standards). Only that estimate enters the ordinary differential equation predictions for the held-outs.

| Quantity | B1 | B2 |
|---|---:|---:|
| Independent mechanical rest gap | .93 | 1.47 |
| Predicted isolated angular rate, radians per model time | 1.16249692 | 1.83749513 |
| Isolated fringe reading | 1.16251729 ± .00001164 | 1.83747597 ± .00001166 |
| Momentum at largest counted mono-mode transfer | .996531 | 1.636223 |
| Capture probability at the central setting, gate 44.5 | .99998734 | .99998734 |
| Capture probability at the low / high wing, offset ±.08 | .338569 / .348173 | .403454 / .412693 |

The momentum scan was centered prospectively on the relativistic resonance; all 17 settings were run. These are grid-resolved peaks with a .01 spacing. A peak at the center checks the predicted mechanical balance. The scale κ enters the transfer *as a function of clock reading*. The peak location alone cannot measure it. For resonant B2 the capture probability at gates 12, 24, 36 and 44.5 was .028715, .316927, .835015 and .999987. In the conjugate Ramsey preparation the two output quadratures at gate 24 were +.243828 and −.362698. Near complete transfer the returning Ramsey amplitude nearly vanished, so its phase at that endpoint provides very little information.

Widening B2 to two counterpropagating modes changed the comparison. At the central donor setting and final gate, the pump coupled to the positive and negative modes with squared matrix-element weights .7 and .3. Among captured targets, the weights were **.634504 and .365496**. Capture fell to **.602359** and the conditional mean recoil was **+.374707** model momentum. Changing the nominal momentum by −.08 or +.08 gave conditional means −.658344 and +1.241040. The two-bin result tests redistribution between distinct recoil outcomes; a single channel fixes the conditional recoil kinematically.

| B2, two modes, central donor, gate 44.5 | Common real exchange U | Compensating pump phase C |
|---|---:|---:|
| Exact target capture probability | .60235923 | .60235923 |
| Conditional mean target momentum | +.37470734 | +.37470734 |
| Coupled target Ramsey X, Y | +.551101, −.498171 | +.551101, −.498171 |
| Counted capture fraction in pump-X experiment | .604665 | .603195 |
| Counted pump X given capture | +1.0000 | −.0036 |
| Counted pump Y given capture (separate copies) | −.0030 | −1.0000 |

U and C agreed on the entire calibration-material scan. Their exact transfer probabilities across all settings agreed to 1.28×10⁻¹⁴ absolute; their complex target return fringes agreed to 5.28×10⁻¹⁴. The different counted fractions are finite-shot fluctuations. The phase read is a joint test of a captured target and the remaining pump memory. The diagnostic would lose its meaning if the pump analyzer axes could be redefined independently between runs.

## What evolves and what is observed

One exchange sector has states D (excitation in the donor), Fⱼ (one radiation quantum in mode j), and Bⱼ (excitation in the absorber). Total spatial momentum is initially zero. At emission the donor receives −qⱼ and radiation carries +qⱼ. At capture the target takes +qⱼ. For donor mass M_d=12, target ground mass M, target gap d and c=1, the supplied diagonal mechanical energies above common ground rest energies are

    E_D = donor rest gap, set to |q₀| + K_d(q₀)
    E_Fj = K_d(qⱼ) + |qⱼ|
    E_Bj = K_d(qⱼ) + sqrt((M+d)² + qⱼ²) − M
    K_d(q) = sqrt(M_d² + q²) − M_d.

The emitter couples D to Fⱼ with magnitude J sqrt(wⱼ), and the absorber couples Fⱼ to Bⱼ with magnitude J=.04. All inverse transitions are Hermitian conjugates. The finite pump can deplete and be re-excited. A quantum can be reabsorbed by its source. The simulator uses exp(−iHt/κ) for the complete interaction. An independent reader predicts the same time series by integrating coupled mode equations in a rotating frame using κ̂. No fitted spectral line shape enters either code.

For a single resonant mode all three energies coincide when q=d(1+d/(2M)). Subtracting the common diagonal leaves a three-site chain with eigenvalues 0, ±sqrt(2)J. An excitation started in D is captured with probability sin⁴[Jt/(sqrt(2)κ)]. The direct many-amplitude solver agreed with this expression to 6.44×10⁻¹⁵ absolute. For two bins, one shared donor amplitude couples coherently to both modes; separate independent line profiles would omit this competition.

The exchange trial starts with a loaded donor and ground-state absorber. The interacting Ramsey trial prepares (V+B₀)/sqrt(2), where V has both materials in the ground state and the same external momenta as B₀. The vacuum spectator and B₀ share the donor state, permitting local target recombination. With the positive-rate read convention the complex quadrature is the conjugate of the B₀ return amplitude multiplied inside the conjugate by exp(+iE_V t/κ). These are different preparations with the identical coupled Hamiltonian at each setting. Finite-shot port counts are preserved for both readouts. Each momentum-channel outcome carries a target velocity. The recoil reader converts that velocity to momentum using the calibrated final rest mass.

Energy conservation holds for the full H. For the B2 two-bin example the initial excess energy was 1.74726044, the sum of mean bare endpoint energies at the final gate was 1.73998927 and the interaction contributed +.00727117. The excited capture branches retain donor recoil energies .10236884 and .12005312 and donor momenta −1.57077415 and +1.70167200, respectively. Omitting the interaction energy would produce a false ledger deficit. A projective occupation measurement while the coupling is on can change the mean interaction energy. The recorded ledgers describe the state before that measurement; a switch-off and physical measurement apparatus would require additional accounting.

## The exact ambiguity that the pump reader breaks

The pump has a degenerate internal doublet prepared in +X. At locally tuned donor gaps above .86 the alternative rule adds exp(i s π/4) to emission in memory branch s=±1; below threshold it equals U. This deliberately chosen counterexample includes no B refit. In each branch let W_s multiply every F or B state by exp(i s φ) and leave D fixed. Then H_C,s=W_s H_U W_s†. Consequently the D-to-B amplitudes change by opposite phases, every occupation probability stays fixed, and every B-to-B diagonal return amplitude stays fixed. Momentum readouts diagonal in channel share the ambiguity. After transfer the fixed-axis memory reads X=cos(2φ), Y=−sin(2φ). A coherent memory preparation and a shared analyzer provide the extra datum. An incoherent mixture of memory labels has no such phase signal. Transforming the analyzer and preparation together with the Hamiltonian is a basis change. The two physical alternatives here explicitly keep the analyzer fixed.

## When conservation forces one energy-to-phase scale

This supplement was specified after the primary test. It addresses an assumption of that test. Consider a finite connected tree with at least two vertices. Fix a Hermitian mechanical H with nonzero edge elements, and allow an arbitrary time-independent Hermitian phase-rate generator K supported on the same vertices and edges. Require conservation of the expectation of H under exp(−iKt) for every initial state. Differentiating at zero and using Hermiticity gives [K,H]=0. Ordinary occupations on one prepared history are insufficient to impose this condition.

1. The diagonal of [K,H] says that the antisymmetric edge quantities Im(Kᵢⱼ Hⱼᵢ) have zero divergence. A finite tree has leaves. Removing a leaf with its unique flux forced to zero and iterating shows that each such quantity vanishes. Thus each edge ratio Kᵢⱼ/Hᵢⱼ is real.
2. Two vertices at distance two have exactly one common neighbor j. Their commutator entry is Hᵢⱼ Hⱼₖ times the difference between the two incident edge ratios. Its vanishing makes those ratios equal. Connectivity propagates a single real ratio r over all edges (a one-edge tree already has a single ratio).
3. Adjacent vertices have no common neighbor other than the diagonal contributions. Their commutator then gives Kᵢᵢ−Kⱼⱼ=r(Hᵢᵢ−Hⱼⱼ). Hence **K=rH+bI** everywhere in that connected sector. Conversely, every such K conserves H. Positivity and a nonzero orientation of r require additional physical input. A clock and an independent energy difference fix its magnitude under the stated conditions.

The exact rational tests gave two real degrees of freedom on both chains and the branched tree, including complex contacts and a flat-diagonal example. On a fully connected triangle K=H² can use the permitted contacts, commute with H, and be linearly independent of H and I. Adding a disconnected vacuum also admitted a third degree of freedom. On the fixed B2 apparatus, adding .04 radians per model time to the whole one-excitation rate changed the two-bin Ramsey pair from (+.551101, −.498171) to (+.372856, +.642545); capture remained .60235923. A common offset has no effect within a sector, whereas an offset relative to the vacuum is measurable. One isolated transition measurement alone cannot separate an unknown sector offset from the action scale.

The theorem fixes the **form** of the rate generator on a specified tree. It assumes a continuous evolution parameter, unitary dynamics, locality in that exchange basis, and knowledge of the *whole* mechanical H, including contact phases. Applying it separately to disconnected materials or runs leaves separate slopes possible. G41's transferable coefficient and vacuum reference were common inputs across those runs. U and C illustrate the importance of specifying contact phases: the diagonal mechanical energies alone are identical. A shared, connected experiment containing both materials is the next test.

## Inputs and scope

| Structure | Supplied or calibrated here |
|---|---|
| Clock and geometry | Fixed inertial 1D axis, a background time parameter, c=1, resting cavity length .125, perfect light return every .25, a common start and ideal synchronization of readout gates. The model takes the clock and spatial unit as given. |
| Mechanics and radiation | Rest energies, relativistic free dispersion, signed mode momenta, recoil partitions, contact topology and couplings. One or two discrete travelling modes and a one-excitation truncation approximate a shared cavity. Finite bandwidth here means two discrete frequency/momentum bins. No spatially resolved propagating Maxwell field or time of flight is computed. |
| Quantum law and readouts | Complex Hilbert space, Hermiticity, the energy-to-phase law and numerical action per radian, Born sampling, ideal balanced Ramsey preparation and axes, a zero phase reference shared with the pump analyzer, a perfectly degenerate pump memory, exact detectors and a calibrated velocity reader. The action estimated from A uses independent assigned mechanical units. The classical alternative to single-quantum preparation is not excluded by these simulations. |
| Coupling to gravity | H gives a total conserved energy including interaction energy. G41 supplies no local stress-energy density or signed gravitational probe. G40's distinction between central and colocated pump energy remains necessary when constructing such a source. No gravity propagation or inference of a physical ruler was performed at this checkpoint. |

## Reproducibility and next experiment

Use the instructions in the archive README. The primary comparison ran 21,181 numerical checks, including correlated outputs, exact controls and finite-shot checks. The largest held-out isolated relative rate error was .001752%. The largest absolute disagreement with the calibrated mode solver was 3.69×10⁻⁶ for occupation probabilities and .000129 for dressed Ramsey quadratures. Full-energy discrepancies were at most 2.67×10⁻¹⁵. All primary thresholds passed. In the formal supplement an initial implementation compared unevaluated symbolic expressions structurally. Expanding the commutator entries corrected the triangle check. Both the failure and its source are preserved; the primary run and its protocol were unchanged.

**G42.** Put A and B in the same connected, autonomous exchange with one mechanically characterized pump and a common radiation mode. Vary independently which material is resonant and which route carries excitation. Predeclare a competing sector-specific slope or hidden phase reservoir that fits the isolated calibrations. Determine whether the connected data constrain a relative action slope and a vacuum-sector offset when contact phases and energy are read independently. Compare a tree to a physically motivated loop; a loop can admit extra energy-conserving generators in the same contact class. A later gravity extension must locate the interaction energy and stress during transfer.
