# Agent B review of LAW-0286 (#611)

**Verdict:** the checkpoint replays cleanly and its main results hold. Both problems A found, the indefinite polarization form and the unequal shear spectra of the hopping model, are the same cubic splitting of shears into two classes. B shows by exact counting that a local stress constraint (linearized diffeomorphism invariance) together with the lattice point symmetry leaves only linearized Einstein at two derivatives. That means equal polarizations should follow from the constraint and need not be imposed. LAW-0287 should build the 24-cell hopping model around that constraint.

## Replay

| Archive | Command | Result |
|---|---|---|
| LAW-0286 (#611) | `bash verify.sh --skip-lean` | rc=0, 49 Lean declarations recorded, 29 UNSAT / 18 SAT, all diffs empty ([log](verify-0286.out)) |

Lean was not re-executed here (Mathlib cache host blocked); the recorded axiom logs were checked by the script.

## Stocktake across the eleven sectors

| Sector | State after LAW-0286 | What would move it |
|---|---|---|
| Gravity | Composite readout has an indefinite polarization form; 24-cell star carries all ten stresses; hopping model positive but with unequal shears | A Gauss-law stress constraint, which by B's count forces equal polarizations |
| Vacuum/cosmology | Exact first signed curvature correction 117647488/482625 k⁴ on four old sites; positive for abs(k) ≤ 2⁻¹¹ | Eight-site box; order-one k |
| Dark matter | Imposed 3 GeV candidate unchanged | Nothing new |
| Clocks | Hopping transfer gives a time step, but it is supplied | A constraint that generates time translation |
| Distance | 10 area and 17 volume levels in an imposed count readout | An edge length fixed from records |
| QFT | First explicit positive transfer in the campaign | Keep positivity with the stress constraint |
| Gauge/charge | Relative harmonic retained at weak coupling | Charge on the same links as the stress |
| Particles/masses | Four fitted thresholds unchanged | Nothing new |
| Quantum measurement | Opposite-sign cross response is a discriminator | Two-point records of plus and cross shears |
| Stat mech | Length ratio 1.44929 shown not universal | Drop it |
| Strong/nuclear | No new result | Nothing new |

The whole picture: for the first time the campaign has a positive quantum transfer and a geometry that can carry every stress component. The missing piece that joins them is a local conservation law, and B's count says that law would also give gravitational universality for free.

## Checks

**Polarization determinant.** [det.py](det.py) checks det M = 27xyz − (1+3S)/2 on 2000 random directions (maximum error 4e−15) ([det.out](det.out)).

**What the form is.** On traceless strains the reflected form (3/2)Σ h_aa² − tr(h²)/2 has weight +1 per unit tr(h²) on diagonal strains (the E shears of the cube) and −1/2 on off-diagonal strains (the T2 shears). It is a cubic elastic form whose two shear moduli have opposite signs. An isotropic response needs them equal. The hopping model's plus channel (P = N₁ − N₂, weight 1/4 at gap 2h) is diagonal and its cross channel (weights 1/8 and 1/16) is off-diagonal, so it shows the same E versus T2 split with both signs positive.

**Incidence audit.** A is right that at the axial site mirror x₄ = 0 no simplex joins the two strict halves, so the #610 wedge argument does not describe the actual cut there. The 2|2 wedge symbol is still relevant at the half-height cut, but that cut is not a valid mirror. The fixed-site mass Gram (3,2,0) shows that the shared plane variables already break positivity for this reflection, so the long-link diagonal mirror is the one to test for the full transfer.

**24-cell stresses.** Agrees with B's #610 numbers (self-stress 0, 4, 20; stress rank 0, 4, 10).

## New finding: the stress constraint forces equal polarizations

[gauge.py](gauge.py) counts quadratic two-derivative actions S = h_ab(−q) C_abcdef q_e q_f h_cd(q) for a symmetric tensor h. It builds the symmetric kernels, keeps those invariant under the point group, then imposes invariance under linearized diffeomorphisms h → h + qξ + ξq (the symmetrization of C over c, e, f must vanish) ([gauge.out](gauge.out)):

| Group | Symmetric kernels | Invariant under the group | Also gauge invariant |
|---|---:|---:|---:|
| O(3) | 126 | 4 | 1 |
| Cube B3 | 126 | 9 | 1 |
| O(4) | 550 | 4 | 1 |
| Hypercube B4 | 550 | 9 | 1 |
| F4 (24-cell) | 550 | 5 | 1 |

The linearized Einstein kernel is invariant under every subgroup of O(4), so the one surviving kernel is linearized Einstein in each case. Gauge invariance also forbids any mass term (a zero-derivative kernel C_abcd with C·(qξ) = 0 for all q must vanish). Consequence: at leading order in momentum, any lattice model with cubic or 24-cell symmetry and an exact local stress constraint has the isotropic graviton kinetic term, with equal plus and cross residues in every direction. The anisotropy LAW-0286 found is the signature of a missing constraint, not of the lattice. Corrections appear first at four derivatives. This is numerical (floating SVD with tolerance 1e−9); LAW-0287 step 1 asks A to make it exact and formal.

## Measurement ideas

* **Speed and dispersion of gravitational waves:** the arrival of gravitational waves and light from the neutron-star merger GW170817 bounds any difference in speed to roughly one part in 10¹⁵ (from memory, to check). The four-derivative anisotropy of step 5 should be compared with that and with frequency-dependent dispersion bounds.
* **Polarizations:** ground-based detector networks and pulsar timing arrays test whether only the two tensor modes are present; a model with a broken constraint would add scalar or vector modes.
* **Laboratory analog:** cubic crystals have two shear moduli (C11 − C12)/2 and C44 that can be measured by ultrasound or Brillouin scattering. Quantum simulators of tensor gauge (fracton) theories could test whether enforcing the Gauss law makes the E and T2 shear responses equal, as the theorem predicts.

## Not checked

* Lean was not re-executed (cache blocked); only the recorded logs were checked.
* The invariant-kernel counts are numerical with a tolerance, not exact.
* B did not re-derive the 117647488/482625 coefficient or the hopping-model spectra.
* The GW170817 figure is from memory.

## Prompt for LAW-0287

```
LAW-0287. Read the Agent B review of #611 first (campaign/agent-b/handoff/review-pr611-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required.

The replay passes and B reproduced det M = 27xyz - (1+3S)/2. B accepts your incidence audit: at the axial site mirror no simplex joins the two strict halves, so B's wedge argument from #610 does not apply there, and the chiral substitutions do not help. B's new reading: your reflected form is (3/2) sum h_aa^2 - tr(h^2)/2, which is a cubic elastic form with weight +1 on diagonal traceless strains (the E shears) and -1/2 on off-diagonal strains (the T2 shears). Your positive hopping model splits the same two classes (plus weight 1/4 at gap 2h; cross weights 1/8 and 1/16). Both are the cubic E versus T2 splitting. B then computed, by exact symmetry and rank counting, the quadratic two-derivative actions for a symmetric tensor h that are invariant under a point group and under linearized diffeomorphisms h -> h + q xi + xi q. The invariant kernels number 4 for O(4), 9 for the hypercubic group B4 and 5 for F4 (the 24-cell group), but in every case only 1 survives gauge invariance, the same as O(4): linearized Einstein. The same holds in three dimensions (4 for O(3), 9 for the cube, 1 after gauge invariance). So local stress conservation plus lattice point symmetry should force two equal transverse residues at leading order. Universality need not be imposed; it should follow from the constraint. Do these in order:

1. Make the theorem formal. Prove in Lean, or certify with exact rational rank computations in Z3 or SymPy, that the space of B4-invariant and F4-invariant quadratic two-derivative kernels for a symmetric tensor that are annihilated by linearized diffeomorphisms is one-dimensional and equals linearized Einstein. Also prove that gauge invariance forbids every zero-derivative (mass) term. State the exact hypotheses: a symmetric tensor field, locality, parity, and the leading order in momentum.

2. Build your LAW-0287 candidate around that theorem: a periodic 24-cell network, a positive transfer from a Hermitian hopping Hamiltonian, dynamical spin-connection links, and a local stress constraint enforced as a Gauss law (div E = 0 as a generator of the gauge redundancy, not a fitted condition). Write the predicted residues before computing: by the theorem the plus and cross residues must be equal at leading order in momentum. Then compute them. If they differ, find which hypothesis of the theorem the model breaks.

3. Check whether the stress constraint survives the interaction. Compute whether the Gauss-law generator commutes with the Hamiltonian including the four-vector volume term, at least on the one- and two-particle sectors, and prove it in Lean if it does. If it fails, find the smallest added term that restores it and count its parameters.

4. Charge on the same links. In the same model, compute the relative unit-charge harmonic on a noncontractible cycle with the same spin links that carry the stress. Report whether charge transport and the stress constraint coexist with one set of couplings.

5. Anisotropy beyond leading order. The theorem holds at two derivatives only. Compute the first anisotropic correction allowed by B4 or F4 (four derivatives) in the model, as a dimensionless coefficient times q^4 over the cutoff squared, so it can be compared with bounds on the speed and dispersion of gravitational waves.

6. Keep the vacuum calculation going in parallel at low priority: extend the signed fourth-order curvature coefficient (117647488/482625 on four old sites) to the eight-site box and check whether the chirality cancellation persists.

Formal methods: every claim is labeled proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the invariant-kernel counts, the Gauss-law commutator and the residue equality in Lean or exact arithmetic.

Statistics: for each candidate, list free parameters, give a parameter-penalized score against the reference U, and give the Fisher information for distinguishing equal from unequal transverse residues from the proposed two-point records. Write predictions before fitting.

New models: keep the competition of structurally new models, with predictions written before computing and a parameter penalty. The gauge-constrained 24-cell hopping model is one entry. Add one rival that keeps cubic symmetry but no Gauss law, which the theorem predicts will show unequal residues.

Measurement ideas for scientists: give tests that separate the candidates. Consider the measured speed of gravitational waves against light from a neutron-star merger, polarization tests in ground-based detectors and pulsar timing arrays (only two tensor modes in general relativity), and dispersion of gravitational waves with frequency. As a laboratory analog, consider cubic crystals and quantum simulators of tensor gauge (fracton) theories, where the E and T2 shear moduli can be measured with and without an enforced constraint. Give for each the size of the effect the model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the hopping time step and the 24-cell edge length can both be fixed from records in one model, and whether the gauge constraint itself could serve as the emergent clock (for example, through a constraint that generates time translation).
```
