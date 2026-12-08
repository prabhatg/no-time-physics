# T30 · A finite partner recoils at a local two-carrier collision

Frozen before the held-out forecast or evaluation. Distinguishable walkers A and B each have positions 0…95 on a periodic lattice and two rails R,L with shifts +1,−1. On each event layer first apply the independent calibrated T28 free rotations to the two rail indices. Then, only where x_A=x_B, apply a joint unitary with the same positive-generator sign convention: on RL,LR it has diagonal c and off-diagonal −i s; its RR and LL entries are one. Finally shift each walker on its own outgoing rail. No prescribed trajectory for B, measurement at a crossing, or external particle impulse is applied. Hold the same unitary fixed for all 19 layers within each specimen. The ring, coincidence test, phase-preserving wires and common event layers are inputs.

## Calibrations

Use T28's measured free-coin file with SHA-256 199b098d02294ce966c89aa15b815710cf52d7ab0979827e859f02af326e2be7. Its rail order is R,L and its off-diagonal entry is −i sin θ. Independently calibrate the joint unit at an isolated coincident vertex before spatial shift, using all four incoming basis pairs. At each selected output interfere its amplitude a with bypass references 1 and i; pairs of measured probabilities |u±a|²/4 return Re a and Im a by subtraction. The physical collision specimen has θ_C=atan2(4,3). Use its reconstructed c,s on the positive branch to forecast the trials. A disabled vertex has identity action. Raw calibration, T28 input and reconstructed contact go into the forecast lock. A fixed external reflector can match the calibrated A rail-flip probability of an isolated RL contact by applying the same c,s to A alone.

## Fixed launch bank

The normalized one-particle envelope at offsets j=−4,…,4 from its center has amplitude (5−|j|)exp(ikj). Use k_A=+π/4 and k_B=−π/4, and spin product RL. All initial states are products. The central positions on approaching cases are (30,54), and on the diverging case (54,30). Every case runs 19 shifts. The finite support and speed-one bound keep the entire left/right light cones between 7 and 77 inclusive, so periodic wrap cannot supply an extra encounter. For ballistic approaching rays the integer-site coincidence condition allows only even initial separation; potential first encounters are at layers 8 through 16 (zero based). Ballistic opposite-rail paths can meet again only after 48 shifts on this ring. On the rotating-coin specimen coherent revisits can occur and are retained. The sum of unmeasured coincidence probabilities over layers is not generally a first-hit probability.

| Case | Launch | Free coins (A,B) | Joint contact |
|---|---|---|---|
| approach | approaching | blank, blank | enabled |
| approach_off | approaching | blank, blank | disabled |
| diverge | diverging | blank, blank | enabled |
| rotating | approaching | A, B (T28 θ=0.1,0.2) | enabled |
| rotating_off | approaching | A, B | disabled |

For every case also forecast a rival with the same independent free coins and A-only reflector fixed at x=42, using the same enabled/disabled setting. Its B walks freely and never sees A. Diagnostic use of that placement is distinct from the joint-coincidence law.

## Momentum, direction and quasienergy records

Use Fourier index n=0,…,95 with k_n=2πn/96 modulo 2π and the forward transform exp(−ikx). Record the full normalized single-walker momentum spectra and the joint-translation sector spectrum P(K)=Σ_{n_A+n_B=K mod 96}P(n_A,n_B), for initial and final states, including the pinned rival. The recoil indicators are B's right-rail probability and its bounded spectral moment H_B=Σ sin(2k_n)P_B(k_n). The latter reports redistribution in momentum space; it has no mechanical momentum units. Record both walkers' corresponding quantities, joint rail populations, direction covariance Cov(1_{A=L},1_{B=R}), total variation (half L1) of P(K) and total probability. Compute the one-step spectral moment ⟨ψ|U|ψ⟩ initially and finally and report real and imaginary parts. This is a moment of the conserved quasienergy spectrum for the time-independent step. No continuous Hamiltonian, additive ordinary kinetic energy, or conversion between lattice units and physical momentum or energy is assumed.

## Forecast lock and scoring

Predict from the measured local matrices using the simultaneous-translation Fourier transform in B's coordinate and relative position r=x_A−x_B. Each K sector evolves separately by shifts r→r+d_A−d_B with phase exp(−iK d_B). Fourier-transform in r to recover k_A, with k_B fixed by K−k_A. For the pinned rival propagate the one-body packets separately; their entanglement-free momentum spectra combine by circular convolution. Lock all five cases' probabilities, spectra and signed observables before running the independent two-position update. The latter uses explicit full two-carrier site amplitudes, physical unitary rotations, direct coincidence blocks and ordinary two-index spatial FFT. No predicted wavefunction is supplied to the evaluator.

For every case require the two solvers to agree on all declared final rail populations, probabilities, norm, single-particle and total momentum bins, and quasienergy moment to 10⁻¹⁰. Numerical norm and total P(K) variation for the mobile law must be below 10⁻¹⁰. Require |⟨U⟩_final−⟨U⟩_initial|<10⁻¹⁰. In the ballistic approach predict relative to approach_off: B's right-rail probability increases by >0.15, H_B increases by >0.15, H_A decreases by >0.15, and Cov(1_{A=L},1_{B=R})>0.05. The fixed rival must change B's corresponding observables by <10⁻¹⁰ while changing the approaching total momentum distribution by TV>0.05. In the diverging case require total coincidence probability summed over layers <10⁻¹² and B's right-rail probability <10⁻¹². For rotating versus rotating_off require >0.01 absolute change in B's right-rail probability or H_B. Preserve complete outcomes and missed forecasts. The merger of rail orientation with a propagation rule is supplied; explicitly distinguish rail recoil from crystal-momentum balance and both from a continuum scattering law or gravity.
