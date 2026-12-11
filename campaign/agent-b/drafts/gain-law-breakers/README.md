# Draft · three ways to break the PROBE-0037 gain-law collision (no count, not frozen, not claimed)

**Collision.** Gains (1, r, r²) on the channels (Z, L, V) give exactly the expected counts of a scale change by r. The counts never fix the unit of length. `check_breakers.py` (seeded; output `check_breakers.out`) adds one datum at a time with r = 1.2.

| Breaker | X (scale 1.2) | Y (scale 1, gain pattern) | What is left |
|---|---|---|---|
| 1. Efficiency from coincidences (L-births seen in pairs by L and a witness) | scale read 1.203 | 1.001 | **separated.** Left: the pair yield per birth, a source law, unless the witness gets its own coincidence check |
| 2. Detectors exchanged between channels | every detector reads 1.20 | every detector reads 1.00 when the pattern belongs to the detectors | **separated if gains are detector properties.** A factor that follows the channel whatever the detector reads 1.20 in Y: that is a production change, not a gain |
| 3. Internal-length channel: zero spacing of an interference record | scale/λ 1.200 (12 zeros) | 1.000 (10 zeros) | **separated.** The zeros stay put under any gain and under strong dead time (1.199). Scaling a and λ together gives a record identical to Y: **the declared no-go** |
| 3b. Normalized pair correlation g2 | 2.00 at gain 1 and at gain 0.5 | — | linear loss leaves g2 unchanged; dead time drops it to 1.22, so this channel needs a dead-time witness |

**Reading.** Each breaker turns the collision into a narrower question: coincidences → pair yield; detector exchange → channel-specific production; internal length → whether λ is fixed. The last is the cleanest. It moves the length unit onto the quantum's wavelength, h/p, which is the repository's open question about Planck's constant.

**Emergent time.** No clock enters any of the three breakers. **Emergent distance.** Breaker 3 is a length standard in wavelengths. Distance becomes a pure number of wavelengths, and a global rescaling of every length including λ stays unobservable.
