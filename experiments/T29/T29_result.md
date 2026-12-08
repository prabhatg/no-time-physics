# T29 · A local two-material Ramsey clock on the diamond graph

Two internal material labels prepared in coherent superposition produced a directly measurable beat. The uniform rest specimen gave **0.1000000000 radians per graph front**. At target speed 0.8 sites/front and packet width 80 sites, a moving local receiver measured **0.05867384 radians/front**. The finite-bandwidth lattice forecast reproduced the fringe. Applying the continuum time-dilation factor to the measured rest beat predicted **0.06000000**. After 240 fronts that forecast missed the complex fringe by **0.31668**, at measured visibility **0.99912**.

At that front the selected vertex x=192 received 0.49827% of launches; the two material populations there were nearly equal. A local Y analyzer gave plus and minus probabilities 0.00497448 and 0.00000819 per launch on separate, identically prepared ensembles for the X and Y settings. Their conditional difference gave Y=+0.99671. The X setting yielded +0.06927. The frequency estimate used the full trace, not this single periodic phase. [Actual local detector outputs](readout.csv) · [Rate fits and acceptance](results.csv)

| Wave preparation | Measured local beat (rad/front) | Central lattice ray | Rest × continuum factor | Final local visibility | Final pooled visibility |
|---|---:|---:|---:|---:|---:|
| Rest-centered finite packet, W=80 | 0.099809 | 0.100000 | 0.100000 | 0.99997 | 0.99813 |
| Shared central v=0.4, W=80 | 0.091294 | 0.091444 | 0.091652 | 0.99951 | 0.00151 |
| Shared central v=0.8, W=80 | 0.058674 | 0.058717 | 0.060000 | 0.99912 | <10⁻¹⁵ |
| Shared central v=0.8, W=16 | 0.058125 | 0.058717 | 0.060000 | 0.99111 | 0.03069 |
| Common k=0.15, W=12 | 0.068316 | 0.069328 | — | 0.99528 | 0.07951 |

The first row is a localized, finite-bandwidth packet. The independent **uniform** rest calibration has exactly zero central momentum width and unit visibility. The common-k row has two different group velocities, so no single rest-based proper-time comparison was assigned. [Rest calibration measurement](rest_fixture.csv) · [Central carriers and frequencies](setups.csv)

## Measurement and controls

T28 measured two signed local rail collisions by reference interference. T29 uses the actual signed matrices for its A and B branches. An initial Ramsey preparation supplies equal A/B amplitudes and common phase at the origin, with specified rail polarization for each carrier. At a selected vertex the analyzer mixes material A and B **on each rail**, then sums the outcome probabilities across rails. X mixes (A±B)/√2; Y mixes (A±iB)/√2. The complex fringe is 2 Σ B conj(A)/m where m is the accepted mass. A phase sweep estimates the relative material phase even if a common wave phase is unknown. The two mixer settings and their shared source phase still require physical references.

At equal k=0.15 and W=12, the A and B centroids were separated by **54.49 sites** after 240 fronts. Pooled visibility fell from 0.98522 to 0.07951. The named moving receiver sampled 0.80575% of launches and retained visibility 0.99528. At shared target v=0.8,W=80, the branches instead differed in centroid by only 0.15 sites at the final front; their distinct carrier momenta already give spatially oscillating cross terms that cancel in the pooled analyzer. Thus a bright local fringe and a tiny total overlap can coexist for two different physical reasons. In a third control, an orthogonal permanent tag distinguished species and was left unread. It removed both X and Y contrasts and preserved acceptance at all 61 sampled fronts. [Tag comparison](tag_control.csv) · [All full-band forecasts](finite_band.csv)

## Phase, speed and bandwidth

G93 measured a comoving phase separately for each material. Here the two central positive-frequency eigenmodes have cos ω_j=cos θ_j cos k_j. A local coherent superposition has relative carrier phase −(ω_B−ω_A)n+(k_B−k_A)x. On the moving ray x=vn this yields the difference of the two comoving frequencies μ_B−μ_A, with μ_j=ω_j−k_jv. The source polarization phase is retained. The continuum comparator substitutes the directly measured rest beat times sqrt(1−v²). Both central forecasts use the same known correction for the rounded integer detector site. The reported fitted rate uses the negative unwrapped fringe phase after that rounding correction, with visibility/acceptance cuts fixed in the protocol. In the broad matched-v=0.8 case the observed centroid speeds were 0.79920 and 0.79981 sites/front.

The full spectral prediction includes the complete Gaussian bandwidth, momentum-dependent rail polarization and both eigenbranches of the measured collision law. The independent real-space evaluator performs successive two-rail collisions and shifts and then records the four detector probabilities. The two methods agreed on every defined complex fringe within **1.63×10⁻¹³**, and on all raw probabilities and contrasts within **1.45×10⁻¹³**. All **116** frozen checks passed, including velocity reversal and the dephasing null. The continuum forecast failure and the finite-bandwidth departures from a central-ray clock are both retained. [Ray and continuum forecasts](ray_forecasts.csv) · [Validation checks](checks.csv) · [Replay](README.md)

This is a relative-phase observable in one simulated two-material system. Its rate depends on packet preparation, overlap, carrier phase, analyzer location and the lattice collision law. It uses the prescribed phase relationship between the two materials, graph front and spatial units, and a moving receiver sampled across repeated preparations. It does not establish exact relativistic time dilation or derive a physical spacetime metric.

![Moving material beat and local versus pooled visibility](T29.svg)
