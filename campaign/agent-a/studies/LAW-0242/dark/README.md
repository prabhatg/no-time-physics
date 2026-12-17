# When does a resting scalaron leave equilibrium?

**A constant-trace material phase can hold the scalar exactly at rest. Its endpoints do not fix the final cold density.** Two causal examples with the same early and late equilibrium curves and the same incoming scalar give cold-to-baryon ratios 0.544 and 5.457. At the fixed 20 meV mass, all five sudden releases tied to known electroweak scales underproduce the supplied density. Fitting the mass instead leaves two particularly interesting torque tests.

[Initial plan](plan.md) · [Matched rival](rival.md) · [Agent B threshold extension](threshold.md) · [Mass fits after threshold results](cross.md)

## A physical condition for holding the field

Use the [parent metric equations, thermal reconstruction and conversion](../../LAW-0240/dark/README.md) and [LAW-0241 fit](../../LAW-0241/dark/README.md). In the flat expanding homogeneous R+R²/(6m²) theory with zero net vacuum term in this epoch let C=3M²m², r=ρ/C, F=(ρ−3P)/C=rτ, Y=Φ−1, x=m times Jordan proper time, V=dY/dx, h=H/m. Use the expanding root of

    (1+Y)h²+hV=r+Y²/4
    dV/dx=F−Y−3hV,   dr/dx=−h(4r−F).

A resting interval requires V=dV/dx=0, hence F=Y constant. Conversely Y=F, V=0 is an exact solution for constant F. With zero chemical potentials and dP/d ln T=ρ+P, this requires a [bag equation of state](https://arxiv.org/pdf/1010.2134#page=4)

    ρ=A T⁴+B,    P=A T⁴/3−B,    B=C F/4,    A=π²gUV/30.

The trace contributes a real energy density. The radiation component obeys the usual dilution law. At the high edge of the transition set B by the trace and A by the remaining energy at that temperature. Density, pressure, temperature, entropy density, Y, V and h are continuous. There is no external impulse. An incoming oscillation must still be excluded by assumption. There is no microscopic derivation of the material phase, its onset, its thermodynamic equilibrium or its perturbations here.

At the [fitted](release.log) √r*=.013846945 (a GR proxy for h), m=20 meV, T*=445.732 GeV, an abrupt change in trace slope requires B^(1/4)=197.81 GeV. At ten times T*, gUV=104.936 is close to the reference entropy degrees of freedom 105.469 but the trace is only **1.26%** of the reference trace. This construction replaces high temperature matter physics. The successful sudden solution inherits a fitted parameter.

## Why matching both phases is insufficient

For l=ln(r/r*) between 0 and d, impose dF/dr=(1−3u²+2u³)dF_SM/dr with u=l/d and F(0)=F_SM(r*). Above the interval use F(d) constant, below it use the original plasma. Integrate the thermal identity

    d ln T/dl = (r−dF/dl)/(4r−F) = d ln(4r−F)/dl − 3r/(4r−F).

The scalar evolves through this interval in [release.py](release.py). For d=0,.01,.05,.1,.2,.4,1 the ratios at L=1/√r=800 are respectively **5.3643, 5.3963, 5.3562, 4.9563, 3.3808, .54436, .04664**. The first three meet the 1% criterion. A linear weight at d=.4 gives .05695. At d=.1 halving or doubling the reference trace gives 1.226 or 20.216. These are sensitivity tests.

For the stronger [matched test](matched.log) fix d=.4 and perturb a=r/(4r−F) by ε sin⁴(πu)cos(πu)/4. Recover F from a. The perturbation and first derivative vanish at both ends and the integral vanishes by differentiating sin⁵(πu). Hence the temperature integral is unchanged exactly and the high and low equilibrium curves agree everywhere outside the transition. The numerical check on T_hi, gUV and B^(1/4) agrees to 10⁻⁹ relative or better. With the same initial state the ratios are

| ε | −.000050 | −.000008 | 0 | +.000008 | +.000050 |
|---|---:|---:|---:|---:|---:|
| Cold/baryon | 5.45709 | .77242 | .54436 | .52886 | 3.93484 |

The first lies inside the marginal sensitivity rectangle but misses 1%. The transition takes about 6.55212 units of x in every case. Changing only incoming V by −10⁻⁸ or +10⁻⁸ at ε=0 gives 1.83769 or .04208. Phase preparation and the interior profile matter independently.

Write b=da/dl. Then 3a² dP/dρ=a−b−3a². Given base 0≤F/r≤.01 and |dF/dr|≤.01, the perturbation bounds |δa|≤.0000125 and |δb|≤.0000125×5π/.4<.0005 imply .30<dP/dρ<.37. This local fluid condition permits a nonmonotone trace. The base bounds and positivity are sampled on grids of 801 and 1601 points, without interval certification. [Lean](Bag.lean) proves six algebraic implications including the thermal identity and conditional sound bound. [Z3 and SymPy](checks.py) check the bounds, constant trace, bag matching, a causal overshoot witness and the primitive. The ODEs and plasma input remain numerical.

## Fixed temperatures and a separate mass fit

Use [PDG 2025 direct top mass](https://pdg.lbl.gov/2025/tables/rpp2025-sum-quarks.pdf), [PDG boson masses](https://pdg.lbl.gov/2025/tables/rpp2025-sum-gauge-higgs-bosons.pdf) and the [lattice crossover](https://arxiv.org/abs/1508.07161). Equating T* to a mass is a test rule. None of these inputs implies a sudden release or the bag phase. The [first calculation](threshold.log) fixes 20 meV and gives the third column. The [last three columns](cross.log) use a separate one-parameter fit for each row.

| Scale | T* GeV | Cold/baryon at 20 meV | Fit m, meV | Nonlinear check | Torque Δχ² |
|---|---:|---:|---:|---:|---:|
| Top | 172.56 | .0121875 | 4.3663 | 5.3548 | −3.32 |
| Crossover | 159.5 | .0072000 | 3.8280 | 5.3566 | −2.86 |
| Higgs | 125.20 | .0013994 | 2.5419 | 5.3554 | +9.73 |
| Z | 91.188 | .00015627 | 1.4692 | 5.3337 | +42.42 |
| W | 80.3692 | .00006387 | 1.1748 | 5.4010 | +54.85 |

The crossover band 158–161 GeV gives .006759–.007663 at 20 meV. For the abrupt onset approximate the initial oscillatory density by C U*²/4, the squared mismatch with U=dF/dx=−(4−τ)hr dF/dr on the plasma side. Assume slow subsequent forcing and h≈√r. At fixed T*, U scales as m⁻³ and the dust estimate scales as m⁻⁴. Fit m from this leading estimate to the [Planck baseline](https://arxiv.org/abs/1807.06209) .1200/.02237=5.36433 and integrate the nonlinear equations as a check. The reference rectangle 5.18747–5.54599 uses marginal two-sigma extremes without joint coverage.

The [95-run torque screen](../../LAW-0239/lab/README.md) reuses the [previous code](../../LAW-0240/carry/fit.py) and [experiment](https://arxiv.org/abs/2002.11761). It reports χ² for Newton plus strength 1/3 Yukawa minus Newton alone, diagonal torque errors and three independently refitted gains. The force data were unused in fitting m here but already studied in this project. The logs include common gap shifts ±1 μm. Half the reference plasma trace moves the crossover fit to 2.693 meV and Δχ² to +6.78. These are exploratory responses with incomplete apparatus systematics, insufficient for discovery or exclusion.

## Interpretation and replay

[history.py](history.py) and [table.csv](table.csv) reuse LAW-0241. The [Saikawa–Shirai fits](https://arxiv.org/pdf/1803.01038#page=48) reconstruct a thermodynamically consistent density up to 5.09% away from the separate density fit on the full grid. Differentiating a small fitted trace may miss narrow features. Neither factor-two variations nor the lattice temperature interval bound this uncertainty. The projected cold density uses

    C [(Y−F)²+(V−U)²/(1+Y)] (T₀/T)³ g_s0/g_s(T) / [4√(1+Y)].

This assumes adiabatic dilution, survival and negligible subsequent excitation and takes the baryon density externally. The first width tests sample L=400,800,1200. Fixed temperatures require later evaluation at L=3500,5000,7000 (65.09,54.68,46.42 GeV). Mass fits use L=5000 m/(20 meV), holding the conversion density fixed. All stay on the original thermal grid. Tighter integrations test the smooth and matched rows and the central fixed-mass projections to 10⁻⁴ relative plus 10⁻⁶ absolute. This tolerance concerns solver convergence alone.

Durations use Jordan metric expansion. Volumes, torque gaps and Compton lengths use metric geometry and external mass calibration. No order counts determine either. A fundamental metric with identical record statistics remains possible.

Run `bash replay.sh` with the parent packages and MATHLIB_ROOT, or `bash replay.sh --skip-lean` for numeric, symbolic and Z3 replay with a stored Lean log check. The four design hashes mark successive stages. The matched and mass-fit extensions are exploratory.
