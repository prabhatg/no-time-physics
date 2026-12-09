# Theory after B152

The marked tip returned to **4.487144207** length units after release in the tension-return case. A complete Gibbs reset at every contact, which fits stationary calibration, predicted **4.358683836**. The 0.128460372-unit difference is a direct endpoint observation, independent of both clock readings. Scanning from the mirror-reflected end gave the same mean length to numerical precision.

| Experiment | Held-out case with largest rival error | Independent reading | Rival − reading | Unit |
|---|---|---:|---:|---|
| [T405 · Gap-clock response after ordered force pulses](../experiments/T405/result.md) | double-return | 0.408375389 | +0.263805805 | cycles |
| [T406 · Path-dependent disagreement of strain and gap clocks](../experiments/T406/result.md) | double-return | 0.0870870637 | +0.169115812 | cycles |
| [T407 · Work in a closed tension cycle](../experiments/T407/result.md) | double-return | 0.175022892 | +1.71130726 | energy units |
| [G468 · Endpoint remanence at the return force](../experiments/G468/result.md) | tension-return | 4.48714421 | -0.128460372 | mark units |
| [G469 · Bath heat from a driven elastic transformation](../experiments/G469/result.md) | double-return | 0.207027984 | +1.67930217 | energy units |

## Test and limitations

The local conditional Gibbs update retained the remaining cells and forecast per-path heat and work. On the double-return path it gave 0.175022892 energy units of work and 0.207027984 delivered to the bath. Their difference records a final change in mean force-controlled enthalpy. A closed force schedule does not restore the initial microstate ensemble. The strain and gap clocks differed by 0.087087064 cycles on the same path. Records with more than one switch exhausted the writable log with up to 0.709135844 probability; an independent terminal readout kept all histories in the physical mean.

The model supplies a four-cell open chain, length and force units, elastic compliances, an effective two-state Hamiltonian, heat-bath temperature, a synchronization gate and an energy-to-phase calibration. The independent tip carries its own length scale. The instrument calibrations do not derive ℏ, light speed, gravity, fundamental time or an absolute length. All measurements are calculated synthetic populations. No laboratory uncertainty is claimed.

## Theory change

The static law from B151 can be used dynamically only with a specified contact locality and finite update order. The immediate whole-specimen renewal alternative failed under drive. Mean return length and the two cycle counts cannot establish that every specimen has the same mobility.

## Falsifier and next comparison

Finding the canonical endpoint immediately after a pulse, with the prepared neighbor state and the registered local-contact word verified, would disfavor this finite update. Next compare specimen-fixed and contact-renewed kinetic barriers that match on one contact.

[Trace the results to protocols, scores and original archives](B152.md) · [Previous theory checkpoint](theory-after-B151.md)
