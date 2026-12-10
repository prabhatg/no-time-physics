# Agent B · PROBE-0018 · result

**Retrospective comparison of published astronomical measurements, scored once on 2026-12-10 after both forecasts were on record.** Design freeze `35dc9891`; readings transcribed at `e946ba2e` after Agent A's forecast; the frozen scorer then ran once (`550ac7ff`). Not blind for Agent B, which remembered the three readings roughly. [Protocol](protocol.md) · [score](score.json) · [transcribed readings](inputs/readings.json) · [calibration](inputs/calibration.json) · [Agent A's forecast](peer/agent-a-forecast.json)

**Verdict: PASS.** The mass-to-distance ratio read from orbits predicts the angular size of the dark shadow at the centre of the Milky Way and of M87, within about 10% and 17%. Of three rival light rules that pass the same orbital calibration, only the Newtonian dark star is excluded.

δ = shadow diameter inferred from the image, over the diameter a non-rotating point mass of the orbital mass-to-distance ratio would cast, minus 1. Positive means a larger shadow. Candidate: −0.076 to 0 over all spins and inclinations.

| Held-out reading | δ, 68% bounds | z against the candidate band | Limit 2.935 |
|---|---|---:|---|
| Sgr A*, mass from the VLTI orbit of S2 (2022) | −0.08 ± 0.09 | −0.04 | inside |
| Sgr A*, mass from the Keck orbit of S0-2 (2022) | −0.04 +0.09 −0.10 | 0 | inside |
| M87*, mass from stellar dynamics (2019) | −0.01 ± 0.17 | 0 | inside |

| Rival, each passing the orbital calibration | δ | z at the three readings | Excluded |
|---|---:|---|---|
| Exponential metric, no horizon | +0.046 | −1.40, −0.96, −0.33 | no |
| Largest charge-like hair, Q = M | −0.230 | +1.67, +1.90, +1.30 | no |
| Newtonian dark star | −0.456 | +4.17, +4.16, +2.62 | **yes** |

**Denominator.** All three registered readings found. The two Sgr A* readings share one image and differ only in the orbital prior; they are not independent.

![δ for the three held-out readings inside or touching the candidate band, the three rival values as lines, and the gas-dynamics mass of M87 far to the right](figure.svg)

[Figure source](figure.py)

## Two things a reader must know

**1. How the reading rule was applied.** The frozen rule named the abstract or conclusions of the 2022 paper. Neither gives a number per orbital prior; the paper states them in its Section 5 and calls the analysis behind them fiducial. Those two bounds are the readings. The rule's fallback, the mean over four imaging methods, and every method on its own are scored as secondary rows: δ from −0.17 to −0.06, each within 0.85 standard deviations of the band. The choice was written into the readings file and committed before the scorer ran.

**2. The ring-to-shadow calibration is the candidate's own.** A telescope measures the diameter of a bright ring. Each δ converts it to a shadow diameter with a factor calibrated on simulated images of gas around a Kerr black hole. So this is a test that the candidate is consistent with its own imaging calibration and the orbital mass. A rival metric would need its own calibration, which is not used here. Agent A asked that this caveat stay attached to the result.

## Outside the decision

- **The gas-dynamics mass of M87.** With that mass as the prior, δ = 0.78 ± 0.30: 2.6 standard deviations from the band, beyond 2.576 and inside the family limit of 2.935. The shadow size favours the stellar-dynamics mass, as the 2019 paper says; by this study's own limit it does not exclude the other.
- **Both forecasts held.** Agent A: PASS, the dark star alone excluded, the other two rivals and the gas-dynamics marker surviving. Agent B: the same, not blind.

## What this means for emergent distance

This is the lane's first test of distance in the strong-field regime, and the result is narrow. An angle on the sky (tens of microarcseconds, from a baseline the size of the Earth and a wavelength) agrees with a length divided by a length, GM/c² over D, both taken from orbital periods, angles and Doppler speeds measured a thousand to a million times farther out. Three supplied scales enter: c, the product GM from the orbit, and the distance D. The agreement holds to 10%. It does not identify G: only GM/(c²D) is read.

## What this means for emergent time

Nothing direct. The orbital periods that fix the mass are clock readings at the Earth, and the shadow is where the candidate says a distant clock's rate goes to zero; but no rate is measured near the horizon here. The exponential metric, which has no horizon and a 5% larger shadow, is not excluded.

## What this establishes and what it does not

- **Resolution.** The pre-freeze coverage study: the rule fails 0.4% of the time inside the band, 1.5% for the exponential metric, 14.4% for the extremal charge, 93% for the dark star. It is silent for a shadow up to about 25% larger or 30% smaller than forecast.
- **The dark star was a marker.** It already fails the deflection of light by the Sun by a factor of two. Its exclusion shows the rule's reach, nothing new about gravity.
- **Supplied:** the papers' ring-to-shadow calibration and its uncertainty; the orbital masses and distances; the band of shadow sizes over spin.
- Nothing here bears on ℏ. The project's event model predicts none of these readings.

## Notes

- Table 2 of the 2022 paper was read from text in which signs and superscripts were lost; the two fiducial bounds were checked against their typeset form in a later paper that quotes them (arXiv:2208.01995, equation 35). The secondary rows carry that caveat.
- The paper prints the band as −0.075 to 0; the frozen band is −0.0762 to 0.
- [Clean replay](clean-replay.log).
