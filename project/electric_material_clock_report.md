# Electrical binding of an event clock through a 0.8c reversal

The simulated clock gained an internal material site, and its binding force came from charge and local electric fields. With 64 trapped radiation packets the clock stayed together and returned home, but it missed the required speed and rate accuracy on all 24 main trips. Dividing the same radiation energy among 256 packets gave **11 of 12** joint passes on the gentler reversal and **12 of 12** on the tighter one, on fresh preparations. Every trip reunited. A second arithmetic implementation produced **12 of 12** and **11 of 12**. A further run with binary128 mechanical arithmetic passed **12 of 12 on both turns**. All three implementations exceeded the project’s target of at least 10 of 12 on each route.

## Where the tension comes from

Three freely moving planar sheets carry charges +2, −4 and +2. They start 0.183102 units apart. In units with unit area and permittivity, each sheet separates two electric fields with the local Gauss jump and energy density

$$ E_R-E_L=Q,\qquad u(E)=E^2/2. $$

Displacing a sheet to the right increases the left field’s volume and decreases the right field’s volume. Energy balance gives the local force

$$ F=u(E_R)-u(E_L)=Q(E_R+E_L)/2. $$

The exterior fields vanish. From left to right the two cell fields are +2 and −2. The inner sheet feels a force of +2, the outer sheet −2, and the two electric stresses cancel at the middle sheet. These numbers follow from the charge preparation. Each cell also holds a finite population of trapped light packets. Their outward pressure balances the electric attraction on average. The force on a sheet follows the planar electrostatic law. [Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, Vol. II, §8–3, equations 8.17–8.18](https://www.feynmanlectures.caltech.edu/II_08.html)

An analytic preparation shows how the flux can be established locally. Split one neutral source at one point into the three sheets. Give the two end sheets equal opposite momenta of magnitude 0.848547. As they separate, each sheet changes the flux at each point it crosses. The field converts 0.732408 of kinetic energy into stored energy by the event at which the sheets reach their prepared separation and are momentarily at rest. The trip simulations initialize that state with trapped radiation already loaded. Building and loading a complete clock from a single source remains open.

A direct check used identical initial trapped packets and suppressed the charges. From an initial span of 0.366204, the uncharged assembly expanded to 11.1797 at home-frame label 8. With the nominal charges the span at the same label was 0.365861.

## Driving and reading the clock

The end sheets each have rest mass 0.8 and the middle sheet has mass 0.4. The only external drive consists of three prepared trains of 2,048 incident packets each. Only the inner sheet reflects these packets. Internal radiation reflects elastically from the boundaries of its own cell. A push reaches the outer sheet through successive collisions with the middle sheet. The total sheet mass, stored field energy, trapped radiation energy, end-to-end rest length and incident drive energy match the previous two-site experiment. For two sheets and one cell the field equations reduce to its constant-tension dynamics. With matching arithmetic the single-cell solver reproduced the previous seed-200 archive’s 247,107 collision records bit for bit.

Between contacts a sheet uses affine null coordinates and normalized momentum q=(energy+momentum)/mass. The next left-moving ray fixes u and the local update is q₁=q₀+(F/m)Δu and Δv=Δu/(q₀q₁). Right-moving rays have the exchanged rule. Each impact closes four-momentum locally. No clock accepts the simulation’s chart label as phase input.

The weak readout carrier crosses the middle sheet and operates the same local two-level exchange gates at the two ends as in the previous experiment. The comparator uses transverse light echoes across the fixed arm of 1/3 on the inner sheet’s actual path. Both are weak probes. Calibration used four separately prepared undriven clocks. For the 256-packet clock, 32 reference echoes span 2.360 calibrated exchange-oscillator cycles. Fractional phase is interpolated between observed returns. Whole ticks use the original population thresholds.

## Results at multiple resolutions

A joint pass requires an actual intersection with the undriven home clock, ordered sheets, and outbound and inbound coast speeds within 0.001c of +0.8c and −0.8c at **all three sheets**. The local rate must stay within 1% in every scored 32-echo interval between first and last turning-packet impacts. Windows start at every eligible echo and at the two edge positions. A guard also rejects readouts with gaps exceeding eight light echoes. The comparison spans 778–779 windows per gentler turn and 509 per tighter turn on the refined clock.

| Test | Gentler turn | Tighter turn |
|---|---:|---:|
| Initial three-sheet clock, 64 packets, joint passes | 0/12 | 0/12 |
| Same first four seeds as initial runs, 128 packets | 3/4 | 4/4 |
| Fresh seeds 400–411, 256 packets | 11/12 | 12/12 |
| Largest 32-echo rate error at 256 packets | 1.116% | 0.951% |
| Largest 16-echo rate error | 1.185% | 1.034% |
| Largest single-exchange rate error | 2.792% | 2.039% |
| Mean traveler/home ratio at reunion, bond clock | 0.70360 | 0.69600 |
| Mean traveler/home ratio at reunion, light clock | 0.70480 | 0.69702 |

On the default arithmetic, seed 400 missed the gentler speed tolerance by 0.000155c and had a 1.116% worst rate error. The other 23 main refinement runs passed both tests. All 24 showed a larger than 1% error on at least one individual bond exchange. A sharper reversal produced **0/4** rate passes despite successful speed and reunion in all four cases. Its worst 32-echo error was 1.824%. Reunion is the first inbound intersection of independently evolved inner-sheet paths. It occurs during braking. In one passing gentler run, seed 401, the clocks counted 139 whole traveler ticks and 197 whole home ticks.

The new packet count changes impulse granularity and the sampling of the trapped radiation at fixed total energy. Both are part of this refinement. On the first four fresh seeds a matched return to 64 packets produced 0/4 joint passes on each route. In the original control set, a single-cell clock with 64 packets passed 4/4 on each route and a three-cell clock with the same total count passed 0/4 on each. The extra freely moving internal degrees of freedom matter for these preparations.

## Two tests of how the force travels

**Remove the turn.** On a passing 256-packet trajectory, deleting the reversal train left the middle sheet’s first 280,284 collisions and the outer sheet’s first 140,669 collisions unchanged. Carrier 32 reached the middle sheet after reflecting off the driven sheet. Carrier 194 subsequently left the middle sheet and delivered the first changed energy to the outer sheet. These carrier identities and energy transfers are checked against a paired replay.

**Interrupt the electric field locally.** In an undriven two-cell clock, convert 0.5 units of incoming neutral energy at the midpoint of the first cell into oppositely charged, outward-moving sheets. The space between the two new charges has zero field. The zone expands until the material boundaries absorb the carriers and acquire their charge and four-momentum. Its neighbors’ local electric forces change on absorption. The far sheet’s own electric field stays unchanged. Its first 24 collisions match the intact clock. The first altered packet left the middle sheet at chart label 0.09439 and arrived at the far sheet at 0.27689. The screening run’s energy and momentum residuals stayed below 10⁻¹⁸. This intervention distinguishes electric stress in a cell from transmission of a mechanical disturbance across the chain.

The symbolic checks reduce the local force identity and the field–matter work balance to zero. Across the 24 main 256-packet trips, sampled total energy and longitudinal momentum closed to absolute residuals below 8.2×10⁻¹⁴ and 6.2×10⁻¹⁴. Every sheet’s Gauss jump agreed with its charge at every checked contact. On a passing trajectory we recomputed **1,933,155 collisions** in three different orders consistent with site and carrier dependencies. Each order reproduced all thirteen stored quantities at every collision bit for bit. This checks scheduling on a realized graph. Reconstructing geometry from unlabeled order remains a separate problem.

## Numerical sensitivity and scope

Replacing one division by multiplication with its reciprocal changes microscopic contact histories over long trips. Repeating all 24 refined runs with the same initial data and this alternative arithmetic gave worst 32-echo errors of 0.969% and 1.037%, and joint counts of 12/12 and 11/12. Seed 405 on the tighter route missed in that repeat. These are paired numerical reruns. They add no independent physical samples.

Repeating all 24 primary trips with binary128 mechanical arithmetic gave 12/12 gentler and 12/12 tighter joint passes. The two worst 32-echo errors were 0.949% and 0.895%. Mean traveler/home ratios were 0.70380 for the bond clock and 0.70472 for light on the gentler route. On the tighter route they were 0.69607 and 0.69700. The largest coast-speed error at any sheet on either route was 0.000575c. The two cases that missed in either extended-precision arithmetic order both passed in binary128. The initial ray labels and source energies use the same binary64 values in all runs. Geometry and phase readout are exported in binary64. Numerical agreement on the aggregate criterion is distinct from convergence of the detailed contact history for each preparation.

Flat null geometry with affine scale, the local Maxwell energy law, elastic scattering, the gate angles and the transverse reference arm are inputs. The model has planar electric flux and ideal material sheets. It has no transverse electromagnetic radiation modes of its own. It has supplied the bond’s tensile energy and local force from a specific matter–field model. A larger remaining step is to read an intrinsic oscillation of the charged material itself with the exchange carrier removed.

## Reproduction

Use Python 3 with NumPy, SciPy, SymPy and Matplotlib, plus g++ with C++17. The higher-precision check uses GNU libquadmath. Run these commands inside the extracted folder. The results directory already includes the per-run measurements, checked summaries, figure data and screening audit.

```sh
export OPENBLAS_NUM_THREADS=1
python trial.py
python trial.py --stage controls
python refine.py
python rounding.py
python precision.py
python audit.py
python summarize.py
python figure.py
```

The quickest mechanical verification is `python audit.py`. The two protocol files record which tests were fixed before observing the 64-packet results and which were added after observing the 128-packet controls. Screening and preparation have separate energy accounts. The weak readouts have no backreaction in either account. The archived screening trace contains every local collision in the intervention and control. The archived turn excerpt covers the first identified relay across both cells. Its columns, in order, are u, v, normalized outgoing sheet momentum, site, carrier, incident direction, stage, incident energy, outgoing energy, force per rest mass, rest mass, left flux and right flux.
