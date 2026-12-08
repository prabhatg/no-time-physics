# A charged clock held together by passive bonds

**Passive bonds were sufficient in this simulation.** On every tested trip with the original fine packet drive and a nominally 0.65c elastic broad layer, the material clock and the light clock met the 1% turnaround criterion. A version that converted vibration into internal heat also passed. On its gentler turn, the amplitude fell by nearly a factor of three between the two coasts. Every material tick still counted as one.

## The change in the apparatus

The earlier clock had a broad positive layer with an actively maintained density. In this experiment, each part of that layer exchanges stress only with its neighbors. Stretching or compressing a bond changes its stored energy. A finite-mass mirror bolted to the middle recoils from incoming packets, and the rest of the material responds through its own dynamics. The narrow negative layer has its own softer elastic bonds, and its electric force acts back on the broad layer. Two negative end charges neutralize the assembly. Their motion and the work done by the field are included.

The density matters because the electric field inside a uniform planar slab is proportional to displacement, with slope set by charge density. Maintaining that slope makes the small-amplitude vibration approximately harmonic. [David Tong, *Electromagnetism*, Figure 14](https://www.damtp.cam.ac.uk/user/tong/em/em1.pdf)

We flew two versions. The first stores energy reversibly in elastic motion and the field. In the second, the two charge distributions also exchange four-momentum wherever they overlap. Some relative kinetic energy becomes internal rest energy. Contact stays active throughout the trip and in the home copy. It has no access to crossings, light echoes, or the turnaround. We removed the external drag bath used in the earlier experiment.

## Results with the original fine packet drive

Each launch, reversal and brake used 131,072 packets. Six fresh placements per route were paired across the two materials. The bulk coast speeds agreed with +0.8c and −0.8c to within 0.000000006c. The center mirror’s mean speed on each actual coast also matched its signed target to within 0.000000041c. Raw ticks occurred whenever the narrow layer’s central material point crossed the broad layer’s central mirror in the original direction. A transverse probe independently counted light-pulse returns there. One stationary calibration for this mesh served both materials and both routes.

| Quantity during reversal | Gentler, elastic | Tighter, elastic | Gentler, internal heat | Tighter, internal heat |
|---|---:|---:|---:|---:|
| Trips passing | 6/6 | 6/6 | 6/6 | 6/6 |
| Worst rate error over 32 light echoes | 0.067% | 0.074% | 0.116% | 0.110% |
| Worst rate error of one complete material cycle | 0.869% | 0.748% | 0.679% | 0.625% |
| Largest sampled broad-layer density change | 0.543% | 0.731% | 0.535% | 0.733% |
| Mean amplitude outbound → inbound, as fraction of broad half-width | .0964 → .0963 | .0964 → .0963 | .0607 → .0205 | .0607 → .0268 |
| Mean traveler/home cycle ratio, matter | .704836 | .697178 | .704775 | .697114 |
| Mean traveler/home cycle ratio, light | .704853 | .697201 | .704853 | .697201 |

Reunion was the first inward intersection of the actual traveler and home marker paths. The home clock also recoils internally. The ratios include launch, coasting, reversal, and the part of braking before reunion. Fractional cycles are estimated after the experiment from adjacent recorded events. For the heat-storing material, the complete counts were 800 traveler ticks and 1,135 home ticks on the gentler trip, and 686 and 984 on the tighter trip. The mean fractional ratios therefore need not equal a quotient of integer readouts.

The 32-echo windows start at every eligible optical return and also at both reversal edges. We scored single cycles independently. Across the fine-drive heat-storing trips, the largest 32-echo error from launch all the way to reunion was 0.1161%. The maximum sampled energy and momentum accounting errors were each below 1.5 × 10⁻⁹ of the initial clock energy in units with c=1. The largest residual across the fine-drive elastic trips was 8.2 × 10⁻⁹. The collision and heating laws conserve four-momentum algebraically. Time-stepping and field sampling introduce numerical error in the integrated solution.

## What can break the agreement?

* **Deliver the same impulse in larger packets.** The prespecified 8,192-packet elastic series passed the 32-echo criterion on all 24 trips, with worst errors of 0.097% and 0.084% for the two turns. Nevertheless, one individual cycle differed from light by 1.83%, and the largest sampled density excursion was 4.67%. A matched 16/8-cell run on the gentler turn at fixed spatial resolution gave a 6.69% peak density excursion with 8,192 packets versus 0.54% with 131,072. Packet granularity is a physical drive parameter. Integrated rates can mask vibration on shorter scales.
* **Weaken the broad material.** With nominal sound speed reduced from 0.65c to 0.14c, the fine-drive examples showed broad-layer density excursions of 11.75% and 15.93%. The raw readout failed both standard turns. Failure magnitudes vary substantially with resolution for this soft material. Extra and missing center crossings make it a poor clock.
* **Increase the internal oscillation amplitude.** At four times the nominal launch amplitude the two fine-drive examples exceeded 3% rate error. Independent early stationary checks across four discretizations put the rate 3.70–3.87% below the calibration. At the shorter numerical step the long high-amplitude home run lost positive finite element widths, including with a local acoustic step limit. Its fully refined reunion ratio is unresolved. The early loss of clock accuracy is already measurable.
* **Leave the apparatus unexcited.** The undriven equilibrium produced zero raw ticks over 500 affine units while the light comparator continued to return pulses.
* **Vary the heat-storing experiment independently.** At 32,768 packets per train, twelve trips with six other placements per route all passed. Worst reversal-window errors were 0.144% and 0.134%. Their outbound-to-inbound amplitude decreases were factors of 2.93 and 2.25. These trials share the same material coefficients and optical arm.

A separate mesh refinement from 16/8 to 24/12 cells and a halved numerical step retained the heat-storing result on one placement per route. Worst 32-echo errors were 0.123% and 0.127%, maximum sampled density changes were 0.585% and 0.744%, and the numerical budget residuals stayed below 8.0 × 10⁻¹⁰. This supports the 1% conclusion more tightly than the last decimal place of any quoted extreme.

## What this says about time

The result removes a mechanical assumption from the previous experiment. A relativistic elastic law and a local electrostatic force let the broad layer preserve its density closely enough for raw material crossings to track optical echoes. Internal heat stores the energy as the vibration dies away. No rule assigns a tick frequency or a momentum-dependent weight.

Flat relativistic geometry, proper charge, inertia, and the bond energy law are inputs. Affine labels along null directions are used to solve for material contacts, light-pulse arrivals, and detector reunions. The numerical cells approximate continuous planar matter. The optical arm is an ideal comparison standard, and the external beams are prepared in advance. The mechanism accounts for the two clocks’ agreement within those assumptions. Deriving the metric or the bond law from a bare event dependency graph remains open.

## Verification and reproduction

The model derivation is in `model.md`. The numerical selections and order of the experiments are in `protocol.md`. The per-flight table and source records are under `results/`. Chart smoothing affects only the displayed amplitude envelope. The tick scores use every recorded crossing.

On Linux, install Python 3, NumPy, SymPy, Matplotlib, and a C++17 g++. From the extracted directory, the first two commands verify the local identities and reproduce a scored flight against the saved results.

```sh
python audit.py
python verify.py
```

To regenerate all scored datasets and the plot, run the following commands. The original distributed-mass implementation pilot is retained as a historical record in its own JSON file. The benchmark code uses the same fixed center mirror mass at every resolution.

```sh
python batch.py primary
python batch.py convergence
python batch.py controls
python heat.py
python fine.py
python limits.py
python refine.py
python rest_check.py
python audit.py
python summary.py
python figure.py
python verify.py
```
