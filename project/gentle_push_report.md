# Accelerating a single-level clock gently to 0.8c

The original push produced 79 matter ticks on an 800-unit force-free coast. Doubling its length and halving its peak force reduced that count to zero at the same mean speed. The two long-coast candidates are the ordinary doubled station and a 128-unit station with a very soft entry. Their 1,600-unit counts appear below. The original arming threshold is used throughout.

## Local experiment

A wall binds a Dirac matter amplitude and an independent optical wave. The initial matter state occupies only the lower positive bound level. The wall responds to both fields and to a prescribed static station bias. The station has no external schedule. At each event the bias depends on position and multiplies the local wall response. Incident field amplitudes come from neighboring causal events. Optical cycles count the local phase winding of the bound optical field. The numerical frontier labels the evaluation order and enters kinematic and template diagnostics. No external clock decides when the force ends or when a tick is counted. The null lattice, geometry, field equations and station are supplied assumptions.

The original bias on the outward path is b(x)=B[1+cos(πx/L)]/2 up to x=L, zero beyond. Increasing L while reducing B preserves the spatial integral of the bias. This normalization sets the starting design. We verify the resulting speed from marker displacement and the two null-coordinate increments on the coast, adjusting bias strength using only measured speed when necessary. For the soft-entry cases the cosine is centered at qR, has support radius R=L/(1+q), and ends at the same x=L. The release bias is B[1+cos(πq)]/2. At q=0.97 and L=128 the peak bias is 49.25% of the original, while the release bias is 0.1093% of the original peak.

Both the detector location, where the material wall equals +0.5, and its calibration are inherited. The detector arms below 0.175110 and then ticks on an upward crossing of 0.189059. It uses the local moving-frame intensity of the difference between the incoming right and left matter amplitudes. Crossings are counted on every update at the marker. The first comparison gate is placed 32 length units beyond the exit so the complete moving numerical window is outside the launch force. The primary coast is 512 units long and the extension adds 288 units. The return station remains beyond all the measured gates.

## Main sweep

At 96 links per wall unit and a numerical half-width of 16, the detector gives the following outcomes. Upper-level weight here is the median normalized squared coefficient on the 512-unit primary coast. Launch covers release to L, and clearance covers L to L+32.

| Spatial profile | Peak bias / original | Mean speed / c | Launch ticks | Clearance ticks | Primary ticks | Extension ticks | Upper weight |
|---|---|---|---|---|---|---|---|
| Original | 1.000 | 0.800154 | 5 | 3 | 51 | 28 | 0.155543% |
| 2× length | 0.500 | 0.800189 | 6 | 0 | 0 | 0 | 0.0389441% |
| 4× length | 0.250 | 0.800232 | 0 | 0 | 0 | 0 | 0.00989735% |
| 8× length | 0.125 | 0.800313 | 0 | 0 | 0 | 0 | 0.00242377% |
| 256, soft entry 0.90 | 0.238 | 0.800210 | 0 | 0 | 0 | 0 | 4.1452e-05% |
| 512, soft entry 0.90 | 0.119 | 0.800274 | 0 | 0 | 0 | 62 | 0.000151011% |
| 128, soft entry 0.95 | 0.488 | 0.800178 | 0 | 0 | 0 | 0 | 3.83236e-05% |
| 128, soft entry 0.97 | 0.493 | 0.800175 | 0 | 0 | 0 | 0 | 3.696e-05% |

The original, double-, four- and eight-length profiles leave successively smaller upper components. Each doubling in this range reduces the median squared upper coefficient by approximately a factor of four. This is an observation over four profiles. For the doubled station, the sampled coast intensity bottomed at 0.178676, above the arming point. The field still contained a two-level oscillation. The ordinary doubled station ticked six times inside the station and then coasted silently. The q=0.97 station was silent from launch through the measured coast on the primary grid.

## Resolving the residual

The mode measurement uses the matter wave across a region extending six units to either side of the wall center. We solve a two-template least-squares system on each saved field slice. Both spatial templates include the boost to the measured coast speed and its spatial phase. The reported weight is the squared upper coefficient divided by the observed Dirac norm in the same region. Each control is a clock initialized directly in uniform motion in its lower bound level, read between the same spatial gates on the same grid. Upper coefficients are a diagnostic of similarity to fixed modes. During acceleration the trap deforms, making an instantaneous population interpretation less precise.

| Links / half-width | Speed / c | 800-unit ticks | Pushed median | Pushed 95th percentile | Direct median | Direct 95th percentile | Pushed coherent power |
|---|---|---|---|---|---|---|---|
| 48/16 | 0.799926 | 0 | 8.82e-06 | 5.01e-05 | 6.15e-06 | 4.36e-05 | 1.45e-06 |
| 96/16 | 0.800175 | 0 | 3.7e-07 | 2.07e-06 | 3.28e-07 | 1.81e-06 | 8.7e-08 |
| 96/24 | 0.800179 | 0 | 3.77e-07 | 2.27e-06 | 3.28e-07 | 1.81e-06 | 9.17e-08 |
| 192/16 | 0.800022 | 0 | 2.75e-08 | 1.05e-07 | 2.5e-08 | 7.36e-08 | 5.7e-09 |
| 384/16 | 0.800002 | 0 | 9.88e-09 | 2.09e-08 | 1.82e-09 | 3.82e-09 | 8.61e-09 |

The entries in this table are fractions. Coherent power measures rotation of the complex interlevel coefficient product at the independently known beat frequency in onboard optical cycles. The uniform-control coherent power on the finest grid is 5.71e-11. The median and percentiles describe deterministic samples acquired along the coast. The finest-grid median for the soft-entry launch is 9.88e-09, or 9.88e-07%. Its 95th percentile is 2.09e-08. The existing direct control has a finite background. The predeclared test requires that the pushed median and 95th percentile both lie within the direct 95th percentile on the primary and finer grid. No tested driven profile passed on both 96/16 and 192/16. Exact absence of upper-level excitation throughout launch and coast remains open. The maximum upper coefficient weight in the instantaneous moving basis during the q=0.97 push on the finest grid was 0.04521%. This transient estimate includes deformation of the trap.

## Longer coast and numerical sensitivity

| Links / half-width | Launch | First 800 units | Next 800 units | Onboard optical cycles, total |
|---|---|---|---|---|
| 96/16 | double | 0 | 0 | 212.69 |
| 96/16 | soft97 | 0 | 0 | 212.71 |
| 96/16 | direct | 0 | 0 | 212.72 |
| 96/24 | double | 0 | 0 | 212.69 |
| 96/24 | soft97 | 0 | 0 | 212.70 |
| 96/24 | direct | 0 | 0 | 212.72 |
| 192/16 | double | 0 | 0 | 212.97 |
| 192/16 | soft97 | 0 | 0 | 212.96 |
| 192/16 | direct | 0 | 0 | 212.97 |

The q=0.90, L=512 profile had a late signal sensitive to both grid and boundary. The 96/16 result changed from zero ticks on the primary segment to 62 ticks on the extension. The 96/24 and 192/16 cases had zero ticks in both segments. The 48/16 result gave 159 and 89. The late count in that case is unresolved. There is no monotonic silence claim covering all soft starts. The ordinary doubled and shorter q=0.97 profiles have the longer dedicated checks in the table.

All accepted driven and direct runs satisfy the predeclared 0.1% relative tolerance on the 512-unit mean speed. The coarsest 48-link mesh shows within-segment drift. Individual 128-unit means in that mesh can differ from 0.8c by up to 0.124%. The longest monitored force-free stretch was 1,600 length units. Later behavior remains open. The numerical test concerns this trap, this station family, and this fixed detector.

## Reproduction

Requires Python 3.12, NumPy 2, SciPy, Matplotlib and a C++17 compiler callable as g++. Run from this directory. The frozen calibration, exact field and detector rules, measured events, raw field slices, projections and summaries are included. Running `python verify.py` checks the archive and independently replays a short launch.

```sh
export OPENBLAS_NUM_THREADS=1
python run.py --den 96
python run.py --den 48 --cases original double eightfold ramp256 ramp512 soft97 direct
python run.py --den 192 --cases double eightfold ramp256 ramp512 soft95 soft97 direct
python run.py --den 96 --pad 24 --cases double eightfold ramp256 ramp512 soft97 direct
python run.py --den 384 --cases soft97 direct
python analyze.py --den 48
python analyze.py --den 96
python analyze.py --den 192
python analyze.py --den 384
python analyze.py --den 96 --pad 24
python long_coast.py --den 96
python long_coast.py --den 96 --pad 24
python long_coast.py --den 192
python figure.py
python report.py
python verify.py
```
