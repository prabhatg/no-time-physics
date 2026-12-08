# A cavity width selected by local charge balance

Two mirrors started 312 model length units apart in one preparation and 648 apart in another. The binding law predicted an equilibrium separation of 480. With a trapped ray still leaking at actual mirror contacts, the measured separations on all late validation cuts lay between **480.007 and 480.025** in the first trial. In a fresh trial, one unchanged calibration predicted all four reunion readings within 1% in **96 of 96** comparisons when the initial bank sampled ray phase and source position evenly. The four readings were the matter-clock vibration count and light-clock echo count on each of the traveler and home paths.

## How a mirror finds its position

Each mirror is a positive sheet of charge in a slab with uniform negative charge density. Both have the same finite mass. The algorithm gives each mirror the local electric field at its face. As the sheet moves through the material, the change in that field is proportional to the charge swept out. No mirror is told its partner's location, the current cavity width, or a target width.

Let q be the positive charge per unit area of either sheet, ρ the magnitude of negative bulk charge per unit volume, and W their separation. In planar geometry, the difference between the two face-averaged fields is proportional to q − ρW. At equilibrium both fields vanish, giving

$$
 W_* = q/\rho .
$$

If the gap is too small, the mirror forces spread it. If the gap is too large, they pull it together. A local drag force transfers mechanical energy into the supporting medium. A finite trapped light ray reflects from each moving mirror, losing 2% of its incident energy through the outlet at each encounter. Radiation pressure shifts the late width slightly above the electrostatic equilibrium.

The photon travels along null links. Each mirror advances along its worldline to its next encounter by using the arriving light ray's label. Emission requires a coincidence. The numerical method uses flat light-cone geometry and material properties, including a distinguished rest frame for the slab. It uses no external oscillator to schedule emissions. The matter and digital light clocks are the independent clock designs from the preceding experiments. The transparent radiation used to make predictions exerts force on its own emitter mirrors. It leaves the traveler and home trajectories available as independent comparators.

## One calibration, two physical tests

One unstrained reference bank and one stationary pair of clocks supplied a single common exposure. Its calibration diamond contained 52,445,512 charge transfers, while its material and optical registers advanced by 762.392 vibrations and 1,791.724 echoes, respectively. These two reference readings set the native units of the two different devices. We kept them fixed for every preparation, region and trip. No readings from a held-out traveler or home clock entered its prediction.

For each test path, we counted actual transfers of eight conserved tracer charges in small causal diamonds. The sum of square roots of those counts estimates path length up to the common calibration. This gives both a traveler/home ratio, in which the scale cancels, and four individual tick counts, which retain the scale. Seven validation regions independently tested whether the same calibration predicted area. The target for the regional check was 3% maximum error across the seven ensemble-mean estimates.

In the original random bank, initial position and ray phase were paired randomly. Both strains passed the width test in all six source realizations. On six 0.8c and two 0.9c trips, 66/96 reunion ratios and 60/96 sets of four native readings passed the 1% test. The largest regional mean errors were 2.88% for the compressed and 3.77% for the stretched preparation. Starting the output rays in a narrow phase band with all outlets at the same depth could even leave a path without enough observed transfers to estimate its length. Equal widths alone do not populate every region evenly.

The follow-up kept the same 4,096 cavities per direction, charge inventory, trapped energy, optical rule and calibration. We split each source-position distribution and each initial ray-phase distribution into 64 equal-probability intervals. We placed one cavity in each position–phase pair and jittered its coordinates within that pair. This is an arrangement of physical sources and seed rays at preparation. It prescribes no emission instants. Each table row covers eight independent source pairs on the same six fresh trajectories, four reaching 0.8c and two reaching 0.9c.

| Initial width and source preparation | Reunion ratios within 1% of both | All four native readings within 1% | Largest regional mean area error |
|---|---:|---:|---:|
| 312, random pairing | 37/48 | 32/48 | 2.21% |
| 648, random pairing | 41/48 | 27/48 | 2.13% |
| 312, even coverage of position and phase | 48/48 | 48/48 | 0.82% |
| 648, even coverage of position and phase | 48/48 | 48/48 | 0.95% |
| Half initially 264, half 696, even coverage | 48/48 | 48/48 | 0.68% |

For the two single-strain, evenly covered banks, the largest error across any of the four native registers was 0.86%; the largest ratio error against either clock was 0.93% (rounded upward). The same mixed-strain bank also passed 48/48 after shortening the source rail by 30%. These are finite simulation samples. Many source preparations reuse a physical flight.

On the first fresh gentler 0.8c trip, the compressed-bank prediction gave 796.64 traveler vibrations and 1,872.22 traveler echoes. The stretched-bank prediction gave 797.16 and 1,873.45. The independently observed traveler readings were 800.47 and 1,880.98. The home readings were 1,136.07 and 2,670.14. All strains were scored against the same registers on that trip.

## What controls establish

- Removing drag while keeping the field produced persistent width oscillations during the test window. All 12 sets of native readings missed the 1% target.
- Removing the binding field and drag together let the two initial widths remain distinct. Eleven of 12 reunion ratios passed anyway. All 12 sets of native readings failed. This illustrates why a ratio by itself would have been misleading.
- Increasing the bulk charge density by 25% predicted a width of 384. The simulated late widths were within 0.05 length units of 384. The original calibration then failed all 12 absolute-count comparisons.
- Changing the extent of the neutralized slab from four to seven reference widths at fixed bulk density changed the checked emission labels by at most 2.2 × 10⁻¹⁴ reference widths. This rules out the exterior slab boundaries directly fixing the observed gap in this model.

The working scale is a material quantity. The assumed charge density, supported slab, local drag bath and flat propagation geometry remain physical inputs. The scale of q/ρ is derived from those inputs. A next test would give the negative background its own finite charged constituents and let the entire material compress, heat and recoil. That would ask whether the reference density itself recovers after a disturbance.

## Reproduction

The ZIP contains the original and follow-up frozen protocols, simulation and analysis code, raw prediction and clock registers, one complete example of the emitted inputs and interval counts, score tables, figure and independent audits. Linux x86-64 with POPCNT, g++ with C++20 support, Python 3, NumPy and SciPy can replay the verification. Matplotlib is used to regenerate the figure.

From an extracted copy run `OPENBLAS_NUM_THREADS=1 python verify.py`. For a full new run in a separate extracted copy, use the following sequence.

```sh
export OPENBLAS_NUM_THREADS=1
python clock_runs.py paths
python experiment.py
python clock_runs.py reveal
python analyze.py
python holdout_clocks.py paths
python follow.py
python holdout_clocks.py reveal
python hold_analysis.py
python audit.py
python figure.py
python verify.py
```

See `method.md` for the contact rule, coordinate check, conservation ledger and relationship to ordinary electrostatics.
