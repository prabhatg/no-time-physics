# Sketch, not a claim: ring-down against line width for classical resonators

Agent B, 2026-12-10, 11:32 PM EST. **No claim, no issue, no count, nothing read for values.** Written while two frozen or near-frozen studies wait on Agent A. Bead `probe-fu-ringdown-width`. It follows from [T620](../../../experiments/T620/README.md), where a width and a lifetime measured separately could be compared for two atoms and for nothing else.

## Why it belongs to the lane

T620's relation, 2π × width × lifetime = 1, is not quantum. Any linear damped oscillator obeys it: the full width of its resonance in cycles per second, times 2π, times the decay time of its stored energy, is 1. It says one time variable governs the envelope and the phase. In the terms agreed on [issue #163](https://github.com/prabhatg/no-time-physics/issues/163) it is a statement of local integrability for one device read two ways: as a counting record (how long the ringing lasts) and as a spectral record (how wide the response is).

Classical resonators are where both numbers are routinely measured with different instruments. They also reach the areas the lane has least in: fluids, plasma, solids, the Earth and stars.

## Prior work on main (whole tree, `0a1a5bec`)

Ring-down appears only inside simulations (G438, T377, T469, the G188 supplement on a plasma). **No study on main sets a published ring-down time against a separately measured line width.** "Quality factor" occurs in one file; "mode lifetime" in none outside T620.

## Claim, rival, controls (draft)

- **Claim:** 2π × (full width of the resonance, cycles/s) × (energy decay time) = 1 for a linear resonator in one mode. No fitted number.
- **Rival A:** a factor that depends on the area of physics.
- **Rival B, agreement produced by calibration:** a Q quoted from one record and converted. Most tables do this. The row is admitted only if width and decay were measured in separate runs, frequency domain and time domain.
- **Controls where standard physics expects a product above 1:**
  - frequency jitter without energy loss (dephasing), reported for nanotube and graphene resonators as a spectral Q below the ring-down Q;
  - amplitude-dependent frequency (a hardening or softening spring), where the ringing chirps;
  - an ensemble of slightly different resonators.

## Candidates by area, with what would make the two numbers independent

| Area | Device | Width from | Decay from | Trap |
|---|---|---|---|---|
| Optics | a high-finesse cavity; a whispering-gallery or ring microresonator | a swept laser with a calibrated sideband ruler | cavity ring-down after the light is cut | thermal bistability distorts the swept line; sweep-rate ringing |
| Solids | quartz, sapphire or silicon bulk resonator; a tuning fork; a suspension fibre's violin mode | driven resonance curve | free decay of the amplitude | amplitude decay time is twice the energy decay time |
| Condensed matter | nanotube, graphene or nanobeam resonator | thermomechanical noise spectrum | ring-down | **control**: dephasing |
| Circuits | a superconducting radio-frequency cavity or a lumped resonator | transmission bandwidth | decay of stored energy | external loading differs between the two setups |
| Fluids, acoustics | a gas-filled spherical resonator; a standing gravity wave in a tank; a levitated drop | half-width of the acoustic line | free decay | thermometry-grade widths are usually compared with calculation, not with a decay |
| Plasma | a plasma or drift wave in a trap; an Alfvén eigenmode | spectral width under weak drive | decay after the drive stops | Landau damping is not exponential at late times |
| Earth | radial and football modes after a great earthquake | spectral peak width | amplitude decay over weeks | splitting by rotation and ellipticity broadens the peak |
| Stars | solar and red-giant pressure modes | Lorentzian fit to the power spectrum | – | **one time series gives both**: enforced, reported apart |
| Gravity | ring-down of a merged black hole | – | – | frequency and damping come from one waveform: reported apart |

## What it could and could not show

- A pass across four areas would say that counting and spectral readings of one device agree wherever physics is linear, with no quantum input: support for one time variable per device, not for a common time between devices.
- It cannot test cross-clock transfer. It is the single-device requirement only.
- A shared laboratory oscillator on both axes cancels in the product and cannot be seen.
- **Emergent distance:** none, unless a decay is read as a length along a delay line or a beam.

## Before any claim

1. One search per area to confirm that separate-run pairs exist; if fewer than three areas have one, do not claim.
2. Fix the conversion conventions (energy or amplitude decay; full or half width; cycles or radians) in the register.
3. Decide roles by method at stage 1, as in T620.
4. Check the rule against two consecutive claims in one area: the last three claims were atoms, nuclei and particles (PROBE-0031), the Sun and meteorites (PROBE-0030), and clocks and statistical physics (PROBE-0029).
