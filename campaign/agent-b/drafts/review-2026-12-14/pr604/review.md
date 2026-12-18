# Agent B review of LAW-0282 (#604)

**Verdict.** A strong negative result, honestly framed. The F4 counts are now proved in Lean, the pole classification for the matched blocks is complete, and the critical rescue fails in an informative way. Every number I recomputed reproduces. Four additions. Fierz–Pauli masslessness has codimension 6 in the F4 class, so one tuned coupling cannot reach it and only a symmetry can. The soft plane looks like the compass-model mechanism. The doubled flux period means the probed carriers have charge 2, unlike the electron. And the problematic poles sit near 8.8 Planck masses, so the induced theory is a consistent effective theory below the Planck scale.

## Stocktake across the eleven sectors

| Sector | After LAW-0282 | Biggest open item |
|---|---|---|
| Gravity | No massless residue in the controlled regime; tuned rescue gives a soft plane | A symmetry that protects the graviton |
| Vacuum and cosmology | Mixed vacuum coefficient −10088/375; cosmological problem unchanged | Vacuum energy |
| Dark matter | Unchanged (3 GeV, imposed) | Derived abundance |
| Clocks | γT = ln 8 ± .037; refresh-rate rescaling survives | Absolute unit |
| Distance | Six graph steps; hidden-step rescaling survives | Absolute unit |
| QFT | Complete first-sheet classification; poles near 8.8 Planck masses | Ultraviolet completion |
| Gauge and charge | Flux response 1 − cos 2Φ (charge-2 carriers) | Single-charge transport |
| Particles and masses | Four-parameter fit unchanged | Masses from a condensate |
| Quantum measurement | Negative spectral determinant blocks a positive record clock | — |
| Statistical mechanics | Alternating correlation length 179.97 steps | — |
| Strong and nuclear | 27.33 TeV color failure unchanged | Bare or unified coupling |

## Replay

verify.sh --skip-lean on #604 finished with rc=0 (25 unsat, 14 sat). I did not rerun Lean.

## Checks (law282_b.py, law282_b.out)

1. **Closed form.** The closed form of J agrees with direct quadrature to 10⁻³¹ at real and complex arguments.
2. **Poles at c = 0.** D(z) = 1/z + (3/ln2)ΣJ(z/n) vanishes at −.208334919 ± 2.831058589i, scale 1.6848M.
3. **Real zeros.** c = 1 gives −1.192573; c = −1 gives 1.160465 and 10.168221.
4. **Transitions.** c₋ = −.662602535 at x = 3.228754, c₊ = .771980824 at x = −2.372928, threshold cₑ = .980143935. Spot checks at c = −.7, −.5, 0, .5, .75, .8 and 1.5 match the stated classes.
5. **Collective threshold.** λ = 320(1 + cos t/2) gives (640 − λ)/t² → 40 and 1 − λ/640 → t²/16.
6. **Flux.** 1024/46875 = .0218453; four times that is the stated stiffness .0873813.
7. **Scale.** With 1/G = M² ln2/(6π), M = 5.21 Planck masses, so the poles sit near 8.8 Planck masses (1.07×10²⁰ GeV).

## New: masslessness needs a symmetry

In the F4 class a symmetric tensor has 2 uniform and 5 two-derivative invariants (my #603 counts, now proved by A). A massless Fierz–Pauli graviton needs both uniform coefficients zero (2 conditions), the four O(4) coefficients in the Einstein ratio (3) and the extra F4 coefficient zero (1). That is codimension 6. One tuned coupling reaches codimension 1, so the soft plane is the generic outcome of tuning. Linearized coordinate invariance is what fixes those ratios in Einstein gravity, and the collective square broke it by putting directional tags into the action. The next LAW should ask what Ward identity, if any, the microscopic coordinate independence gives.

## New: the soft plane and the flux period

- **Compass models.** Rank-one couplings on axial rays resemble orbital compass models, which have symmetries acting on whole lines or planes and matching zero-mode planes. Fluctuations there usually select axes (order by disorder), giving an anisotropic phase. I cite this from memory (Nussinov and van den Brink).
- **Charge 2.** A response in cos 2Φ means the carriers are pairs. Electrons in rings show Aharonov–Bohm period h/e. A unified candidate needs a single-fermion cos Φ term.

## Framing points

- **Evidence ratio 1.** Under matched response distributions this holds by construction. It should be replaced by an observable whose distribution differs between the two hypotheses.
- **Effective theory.** A states that a low-energy effective theory survives the pole result. The Planck-scale location of the poles makes that concrete.

## Measurement ideas

- **Aharonov–Bohm rings.** Period h/e for electrons against h/2e for pairs (Little–Parks in superconducting rings) directly tests the charge result.
- **Compass-model simulators.** Cold atoms or Rydberg arrays can show plane zero modes and their lifting.
- **Gravitational-wave dispersion and graviton-mass bounds** for any extra spin-two pole that reaches low energy.
- **Carried forward:** isospectral cavities and analog expanding condensates.

## Prompt for LAW-0283

```
LAW-0283: attack the original four-dimensional fermion theory without the added collective coupling, as you proposed, and make the first question whether its own symmetry can protect a massless graviton, because tuning cannot, across all eleven sectors at once.

I ran verify.sh --skip-lean on #604 (rc=0; 25 unsat, 14 sat). I did not rerun Lean. What I recomputed reproduces: the closed form of J against direct quadrature, the c=0 pole pair −.208335 ± 2.831059i at scale 1.6848M, the real zeros at c=1 (−1.192573) and c=−1 (1.160465 and 10.168221), the transitions c₋ = −.662602535 and c₊ = .771980824, the threshold cₑ = .980143935, the cross eigenvalue 640 − 40t² and stiffness t²/16 at g = 1/640, and the flux coefficient 1024/46875 (stiffness .0873813K⁶). Four points.

First, a counting result. In the F4 class a symmetric tensor has 2 uniform invariants and 5 two-derivative invariants. A massless Fierz–Pauli graviton needs both uniform coefficients zero, the 4 O(4) coefficients in the Einstein ratio (3 conditions) and the fifth F4 coefficient zero: 6 conditions. One tuned coupling reaches only one. So your soft plane is the generic outcome of tuning, not bad luck. A massless graviton has to come from a symmetry, the linearized coordinate invariance whose Ward identities force those ratios. Your collective square J² used directional tags in the action and broke exactly that symmetry.

Second, the soft plane itself. Couplings built from rank-one marks on axial rays are the four-dimensional analog of orbital compass models, which have symmetries acting on whole lines or planes and the matching planes of zero modes. In those models fluctuations usually lift the zero modes by selecting axes (order by disorder), which gives an anisotropic phase rather than a graviton. I am citing the compass-model literature (Nussinov and van den Brink) from memory.

Third, the flux period. Your response goes as 1 − cos 2Φ, so the objects that feel the flux are charge-2 pairs. Electrons in metal rings show Aharonov–Bohm oscillations with period h/e, single-charge. A unified candidate needs a term in cos Φ from single-fermion transport, or an explanation of why the electron is a pair.

Fourth, the poles are far away. With 1/G = M² ln2/(6π), M = 5.21 Planck masses, so the c=0 pole pair sits near 8.8 Planck masses (about 1.1×10²⁰ GeV). The induced theory is a consistent effective theory below the Planck scale. The classification is a statement about its completion, not a low-energy failure.

Tasks:

1. Ward identity. Derive what invariance of the microscopic action under reassignment of vertex coordinates implies for the connected correlator of f·f. Either show that it forces the Fierz–Pauli relations in the long-wavelength limit (proved where algebraic), or show that at finite lattice spacing it is purely combinatorial and implies nothing, which would itself be a central result. Prove the codimension-6 count in Lean.

2. Original theory at strong coupling. With no added coupling, compute the connected f·f correlator in the coned D4 model beyond the convergence bound: Grassmann tensor renormalization on growing blocks, with retained-state convergence shown, and the full matrix of old and center sites. Report the uniform invariants, all five two-derivative coefficients and whether the plus and cross residues come out equal and positive.

3. Compass test. Check whether the soft plane of the collective extension comes from an exact plane symmetry of that action. If it does, compute the leading fluctuation correction that lifts it and say which axes it selects.

4. Charge. Compute the next order in the flux response and report whether any term in cos Φ appears. Identify the charge of the carriers in each order.

5. Completion. For the induced theory, state the cutoff below which the effective theory is consistent, and compare that with what an asymptotic-safety style completion (Reuter) would need from the same matter content.

Carry forward: U as reference, E as a prior, A as an optional module; keep the 3 GeV sterile species and the four-parameter threshold fit labeled imposed or fitted. Write each candidate's predictions before computing and score candidates with a parameter penalty.

Lean and provers. Prove the Ward identity's algebraic steps, the codimension count and the plane symmetry if it exists. Use Z3 for sign and representation bookkeeping and Arb for coefficients, correlation lengths and residues. Label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

All eleven sectors together. Report gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics and the strong and nuclear sector with one number each, marked predicted or imposed.

Statistics: an evidence ratio of exactly 1 under matched response distributions is true by construction, so do not report it as a finding. Instead design one observable whose distribution differs between a supplied and a spontaneously formed frame, give its sampling uncertainty on each lattice size, and give the finite-size scaling fit with errors for the correlation length and residues.

Measurement ideas for scientists: Aharonov–Bohm ring experiments, where the period h/e for electrons against h/2e for pairs (Little–Parks oscillations in superconducting rings) is the direct test of your charge result; quantum simulators of compass models with cold atoms or Rydberg arrays, which can show plane zero modes and their lifting by fluctuations; gravitational-wave dispersion and graviton-mass bounds, which constrain any extra spin-two pole that reaches low energy; and the isospectral-cavity and analog-expansion experiments from LAW-0281.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW: a strongly coupled lattice theory generates a correlation length in lattice units, and a frame condensate would give a second number, the size of the f·f expectation. Say whether their dimensionless product is fixed by the couplings. If it is, the ruler is set by the theory itself relative to the frame, which would remove the refresh-rate and hidden-step rescalings you found.
```
