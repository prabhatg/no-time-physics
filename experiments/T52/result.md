# T52 · Two transitions, one finite source

One doubly excited source can pay for two distinguishable traveling photons in the same preparation. The simulated probability was 0.1296. In the AB order, each isolated opening had probability 0.36. A miss at both gates occurred with probability 0.4096. The remaining two histories each had probability 0.2304. No auxiliary herald or pumped photon accompanied either gate.

| Order, both emissions | First photon energy | Second photon energy | Final source kinetic energy |
|---|---:|---:|---:|
| AB | 0.662316726 | 1.190505474 | 0.211756822 |
| BA | 1.284446693 | 0.568375507 | 0.211756822 |

Energies are in the supplied unit E0. On AB, the sum of the two photons is 1.852822200 and the internal mass release is 2.064579022. The remnant takes momentum −1.852822200. An A miss leaves the source available to emit B at 1.284446693. A single bare-gap or fixed-line rule misses the shift of 0.093941219. Both histories end in the same ground state when both gates succeed.

The prediction uses right- and left-null components U=E+p and V=E−p. Rightward emission preserves V. If a transition lowers invariant mass M to m, conservation gives photon energy (M²−m²)/(2V). The scorer independently solves the final massive energy shell in the lab, applies a two-mode unitary, and records every hit and miss. Across stages the largest energy or momentum residual was 1.78×10⁻¹⁵. The unchanged A bench fixes a gate, including its signed quadrature. Transferring the gate to B is a constitutive hypothesis of this device. A plus-state photon and a photon entangled with an unread orthogonal polarization mark have conditional X+ probabilities 1 and 1/2. This measures an H/V relative phase against a prepared analyzer. A spectral self-phase observable was not used.

G108's simulated free-minus-bound energies supply the two rest-mass differences. The transducer, excitation preparation, rest mass, collinear null propagation, direction, c=ħ=1, polarization reference and eight-unit emitter proper-time gap are supplied. Switching the resonant exchange costs zero mean work on the stated initial superposition histories because it acts within an equal-energy subspace and its generating quadrature has vanishing expectation. The initial stored excitations pay the radiated energy. A microscopic transition selection rule, finite bandwidth and an independent derivation of proper time remain open.

Read each stage and its prefix weight in emissions.csv. Final-stage weights are the unconditional path probabilities. observations.csv includes the analyzer counts weighted by final path probability and photon multiplicity. bench.py, predict.py and measure.py specify the separate bench, forecast and scorer. The figure compares the measured line centers across histories.
