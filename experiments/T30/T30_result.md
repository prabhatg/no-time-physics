# T30 · A mobile partner recoils while the pair retains its total crystal momentum

Two finite packets crossed on a ring. A local gate could exchange their rail directions only on sites they occupied together. The initially left-moving partner B emerged on the right-moving rail with probability **0.321107**. Its momentum-space readout increased by **0.513772**, while A's decreased by the same amount to six decimal places. The distribution of the pair’s total crystal momentum stayed fixed. Replacing B's role in the collision with an external reflector at site 42 kept B unchanged and altered the total momentum distribution by **0.575375** in total variation.

| Approaching ballistic packets | B moving right | B spectral readout ⟨sin(2k_B)⟩ | A spectral readout ⟨sin(2k_A)⟩ | Rail covariance | Change in total K distribution |
|---|---:|---:|---:|---:|---:|
| Contact disabled | 0 | −0.800000 | +0.800000 | 0 | 0 |
| Mobile local contact | 0.321107 | −0.286228 | +0.286228 | +0.217997 | <10⁻¹⁵ |
| Reflector pinned at x=42 | 0 | −0.800000 | −0.224000 | 0 | 0.575375 |

The two signed spectral readouts are dimensionless, periodic probes of the measured distributions. They are distinct from the group direction carried by a rail and from mechanical momentum in SI units. The conservation test uses **all 96 bins of K=(k_A+k_B) mod 2π**, including bins with negligible populations. It does not infer conservation from cancellation of the two scalar readouts. [Momentum spectra](spectra.csv) · [Momentum and quasienergy ledger](ledger.csv) · [Figure](T30_recoil.svg)

## Which packets could meet?

The calibrated contact sends RL to (3/5)RL−i(4/5)LR and applies the reverse exchange symmetrically. Tomography measured all sixteen complex matrix entries against bypass references. Two approaching ballistic packets centered 24 sites apart can meet only when their initial separation is even. Their finite envelopes put 145/289 of the launch probability in that sector. Each such trajectory has exactly one opportunity to scatter during the 19 layers. Multiplying by the independently calibrated 16/25 rail-exchange probability gives **464/1445**, the simulated reversed-partner fraction. In the diverging control there was no coincidence or reversal. With all packet light cones lying between sites 7 and 77 on a 96-site ring, the periodic boundary produced no additional collision. [Contact calibration](contact_bench.csv) · [Coincidence by layer](layers.csv) · [Exact ballistic check](formal/README.md)

The directions of the mobile partners were correlated: in the ballistic case A moved left exactly when B moved right. This joint pure-state simulation also gave B a reduced purity of 0.462313 after the collision, compared with one initially. Purity is a supplementary diagnostic. With the independently calibrated T28 rotating coins active on both partners, the probability of B exiting on the right rail rose from **0.066586** with contact off to **0.353339** with contact on. Those coins can create coherent revisits. The by-layer coincidence table counts exposure at each step without imposing a first-hit measurement. [T28 free-coin inputs](T28_calibration.csv)

## What is conserved

The onsite condition x_A=x_B, both free-coin gates and both shifts commute with translating the two carriers together. Therefore each total-K sector evolves unitarily and retains its norm. A fixed-site reflector breaks that symmetry. The reflector can reproduce A's calibrated rail-exchange probability on a local RL input, yet its support can absorb momentum and no mobile degree of freedom is available there to record recoil.

The time-independent one-step unitary also fixes a quasienergy spectrum modulo 2π per layer. The measured spectral moment ⟨U⟩ changed by at most 1.34×10⁻¹⁵ across all cases and both models. Constancy of this moment is an internal Floquet check. Ordinary additive energy, rest masses in physical units, and a continuous two-body Hamiltonian have not been specified. This provides one local quantum interaction with recoil and discrete translation symmetry under an assumed event rule. Recovering electromagnetic or gravitational dynamics requires additional tests.

## Verification

The forecasts evolved each K sector in relative position, using the measured local matrices. Only after sealing the full spectra and ledgers did an independent evaluator evolve both position coordinates directly. Its maximum error against the forecast across initial and final single-particle and total-K bins was 2.09×10⁻¹⁶. The largest change in P(K) on any mobile specimen was 8.28×10⁻¹⁶ in total variation. All **125 checks** passed. [Protocol](T30_protocol.md) · [Locked spectra](forecast_spectra.csv) · [Checks](checks.csv) · [Replay](README.md)
