# Can a mobile charged material recover its density and keep a clock calibration?

**Yes in a finite simulation, provided enough of the heat that produces pressure can leave the sample.** We compressed or stretched every material cell, including the cavity and the negative charges around it. With efficient radiative cooling, the earlier calibration predicted both the traveling and home matter clocks and both light clocks to within 1% in all 48 comparisons on three fresh trips. When the material retained that heat, the same 48 traveler/home ratios passed, but every comparison of the four individual readings failed.

## What moved, and what set the density

The supported uniform slab from the preceding experiment was replaced with a free specimen of nine mobile charged planes separated by eight compressible material cells. Two internal positive planes served as mirrors. All five negative planes, both exterior faces and the remaining positive planes could recoil. No plane was pinned. We applied the initial deformation to the whole specimen, including every cell on either side of the optical cavity. The external rail carrying the independent emitters and the clock flight fixture were held fixed.

The net charge is zero. Across each plane, the enclosed charge fixes the jump in electric field, giving all eight cells the same inward electric tension. The compressible matter in a cell supplies outward pressure. In its rest frame a cell of width d has stored energy

$$
 U(d)=T d + A/d,\qquad d_* = \sqrt{A/T}.
$$

The electric field supplies T, and the material equation of state supplies A. The local material rule uses current strain and stresses at the two faces. It never takes a target density or total cavity width as an input. We chose the cold constants before scoring to make four equilibrium cells commensurate with the preceding 480-unit optical cavity. This choice establishes interoperability with the previous emitter; 480 is not a parameter-free prediction about an arbitrary material.

At release each microscopic gap was either 65% or 135% of its equilibrium proper length. The optical gap consequently started at 312 or 648 in the initial local material rest frame. A third preparation used unequal cell strains, with an average of 82.5% of the unstrained bulk length. We separately measured the full-specimen negative charge density, the density assigned to each individual cell, and the cavity width at common rest-chart cuts. On the compressed run, negative planes reached approximately 0.448c during relaxation. One trapped ray leaked from the outlet only when it struck that moving mirror. Both mirrors took the recoil.

Neighboring material elements dissipated their relative motion through local exchanges conserving total four-momentum. We tried three physical dispositions of the deposited energy. It could remain in degrees of freedom that add inertia, it could increase the cell's pressure, or the pressure-producing part could convert into escaping thermal radiation.

## What happened when heat could produce pressure

The final comparison used exactly the same three new trips in each row, two reaching 0.8c and one reaching 0.9c. Eight source realizations and two initial strains gave 48 comparisons. A pass in the last column required all four native readings to be within 1%. Predictions were frozen before the clock registers were enabled.

| Fate of pressure-producing heat | Reunion ratios within 1% of both clocks | All four native readings within 1% | Worst individual count error |
|---|---:|---:|---:|
| Retained in the material | 48/48 | 0/48 | 4.99% |
| Radiated slowly | 48/48 | 7/48 | 2.56% |
| Radiated ten times faster | 48/48 | 48/48 | 0.94% |

The strong-cooling samples on late measurement cuts had the following physical dimensions.

| Initial preparation | Late cavity width | Bulk negative-charge density / cold density | Largest individual cell-density error |
|---|---:|---:|---:|
| Compressed to 65% | 480.0014–480.0088 | 0.9999861–0.9999979 | 0.0041% |
| Stretched to 135% | 480.0019–480.0081 | 0.9999878–0.9999977 | 0.0036% |

The source prediction used the same stationary calibration file as the earlier supported-slab experiment. No normalization was adjusted for the new material, initial strain or thermal emission rate. Eight conserved tracer charges on the optical pulses provided the independently counted events. Escaping thermal light was a separate transparent, uncharged mode. Against fixed geometric areas, the largest absolute ensemble-mean error among seven validation regions in the faster-radiation case was 0.81%.

On the first 0.8c flight, the compressed-bank prediction for the traveler was **797.13 matter vibrations and 1,873.36 light echoes**. The clocks recorded **799.98 and 1,879.85**. The corresponding predicted home readings were 1,132.93 and 2,662.54, against 1,135.15 and 2,667.95 recorded. Fractional final cycles were interpolated at the same reunion event. The 48 comparisons reuse three flights; they are not 48 independent trajectories.

## What the preceding trials and controls show

- In the first trial all of the recovered bulk densities, individual cell densities and cavity widths passed the 0.1% target for compressed, stretched and nonuniform specimens when dissipated kinetic energy increased local mass without thermal pressure. Compressed and stretched specimens passed 96/96 four-register comparisons on six new flights. The nonuniform specimens passed another 48/48. This result assumed zero thermal expansion from that stored energy.
- In the second trial a strong conversion of strain heat into pressure increased the late compressed cavity width by **4.53%**. The stretched cavity ended **2.06%** above its cold width. Both widths agreed with the independently calculated equilibrium for their final cell coefficients. All 64 clock-ratio tests passed and all 64 absolute-count tests failed. The weaker pressure conversion passed 55/64 absolute-count tests.
- Turning off the dissipative interface exchanges left the sample oscillating. All 12 native comparisons in that control failed. Raising cold A by 21% predicted a 10% increase in equilibrium width. The measured width was within 0.0012% of that prediction and the original calibration failed all 12 native comparisons. All 12 ratios still passed.
- In the limit of no compressive pressure the field energy decreases monotonically when the chain shortens. The model has no finite static spacing in that limit. For the dark, inviscid, 65%-compressed edge cell, the outer sheet reaches its neighboring plane after 0.3281 nominal light-travel lengths in the initial local frame. The ordered-cell equations cease to apply at a crossing.
- With the production increment halved, all pass/fail totals for the principal cold, hot-retained and fast-radiating comparisons stayed the same. The largest individual change among refined count or ratio predictions was 0.56%. The files retain both sets of errors.

## Relation to physics without fundamental time

The integration variable labels null fronts. Null-ray intersections generate optical releases. In the material rule, neighboring stresses move charges and local excitation deposits can release radiation. The numerical solver can change its step or its inertial chart without changing the physical definition of a reading. The model assumes flat Lorentzian geometry, including metric lengths for stress and cooling, and a material equation of state. It also assumes the thermal radiation can escape. This establishes a conditional, relational prediction of clock readings with mobile background matter. Geometry and the material constants have not yet been derived from a bare dependency graph.

The next discriminating experiment is a partially opaque material. Give thermal photons a local probability of reabsorption and let absorbing cells recoil, heat and radiate again. This would test whether escape and density recovery follow from optical depth and sample size under the same original calibration.

## Reproduce

The archive includes the three frozen protocols, source and clock simulators, previous calibration, prediction commitments, full material histories, reunion registers, score tables, finer-step replays and independent audits. Linux x86-64 with POPCNT, g++ supporting C++20, Python 3 and NumPy are needed. Matplotlib regenerates the figure.

For a replay of the supplied artifacts from the extracted experiment directory, run:

```sh
OPENBLAS_NUM_THREADS=1 python verify.py
```

For a fresh run in another extracted copy:

```sh
export OPENBLAS_NUM_THREADS=1
python clock_runs.py paths
python medium.py
python observation.py
python clock_runs.py reveal
python thermal_clocks.py paths
python thermal.py
python thermal_clocks.py reveal
python cooling_clocks.py paths
python cooling.py
python cooling_clocks.py reveal
python score.py
python audit.py
python therm_checks.py
python resolution.py
python figure.py
python verify.py
```

Full derivations, conservation laws and the scope of locality are in `method.md`. The source files for each frozen stage are kept individually replayable.
