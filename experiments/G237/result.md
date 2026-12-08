# G237 · Per-launch signed work and heat crossing a finite receiving radius

The advance tag-transport calculation reproduced 276/276 energy, signed-flow, terminal and sensor-work comparisons per transport world. These counts combine two guides, six prepared launches per guide, two species, multiple sensors and dependent accounting rows. Interchanging the entire heat-channel law passed 196/276 in either direction. Both worlds began with the same 0.75 stored/0.25 heat source split. The independent forward trajectory solver located crossings of all three physical surfaces. Across the two worlds and both layouts it recorded 220 central-radius passages and 440 separate flanking-sensor passages.

| Per original launch, either guide | Both mobile | Heat held at source |
| --- | ---: | ---: |
| Stored energy crossing outward / inward | 1.7025 / 0.7725 | 1.7025 / 0.7725 |
| Net stored energy through R | +0.9300 | +0.9300 |
| Heat crossing outward / inward | 0.5100 / 0.2100 | 0 / 0 |
| Net heat through R | +0.3000 | 0 |
| Heat dissipating inside the source | 0 | 0.4325 |
| Three local sensors' combined work | 0.07416 | 0.03960 |

In preparation 1 all four traveling packets in the mobile case traversed the radius twice. The stored and heat channels respectively measured +0.75 then −0.75 and +0.25 then −0.25 in aggregate. Preparation 0 never emitted a packet. They had identical final net outward transport but different force and atom records. In preparation 2 a subset reflected twice and re-exited. As a result the outward stored-energy total was 2.25 despite only 1.50 units having been released. Tag identity and signed direction prevent repeated visits from being mistaken for new energy. The three sensors straddle the same radius; do not add their fluxes. Their battery work is additive.

Each row of crossings.csv has the original launch weight, material, tag, species, passage, direction and local reference time stamp. Terminal categories separate final absorption inside, absorption outside, insulated source heat, escape and in-flight packets. At this chosen horizon all realized packets reached a terminal. A complete outcome row exists for preparation 0 even though its crossing list is empty. The source keeps operating if a separate clock carriage has been caught. The original-launch weights in launches.csv already include that stop's probability. The correct pre-launch transport law is a hypothesis about the guide. The short calorimeter alone cannot choose between mobile and insulated heat. [Local radius records](crossings.csv) · [All terminal packets](terminal.csv) · [Frozen tag forecasts](forecast-crossings.csv) · [Per-launch outcome weights](launches.csv) · [Piston readouts](piston-records.csv)

The pre-launch and held calculations use distinct numeric routes. The advance solver operates in local reference angle with measured piston response and supplied preparation geometry. The held apparatus evolves actual material quadratures and packet flight in a laboratory coordinate and reports readings from finite local counters. All registered source-closure and launch-weight checks passed. The short calibration history is included alongside the experiment's pre-score history. [Protocol, physical assumptions and units](protocol.md) · [Pre-launch predictions](predictions.csv) · [Independent observations](instrument.csv) · [All predictions including failed alternatives](observations.csv) · [Conservation and denominator checks](checks.csv)

![Pre-launch model comparisons](figure.svg)
