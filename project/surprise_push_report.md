# Can a recoiling clock decide when to report its own motion?

A paired-pulse emitter had no advance information about an incoming push. A sensor that could respond at the moment its own sheet received a sufficiently large momentum transfer kept **104 of 104 pushed cavity laps within 0.1%** of the independently accumulated path length. Its largest absolute error was **0.01069%**. A sensor responding promptly to its adjacent dissipative bonds reached **85 of 104**. Both were simulated instruments with ideal local comparators.

The distinction matters on a short out-and-back excursion. Two strong pushes can almost cancel in the specimen's final momentum. A pair of pulses emitted at each reversal can still tell distant receivers how much path the emitter accumulated between the two pushes. A sensor that waits for an echo can lose the first part of that record.

## The test

We reused the preceding finite, charged-sheet material, thermal radiation and capture, readiness condition, and four-cell cavity. The three preparations were a cold 17-sheet specimen, an initially compressed 17-sheet specimen allowed to recover, and a 25-sheet specimen whose outer layers were initially compressed and whose core was cold. A material scan triggered the first optical probe after three acceptable traversals. Each scored record started at the first complete optical return and ran through ten more cavity round trips.

A pair emitted at the anchor reached independently powered stationary drive heads at different distances. Each armed head returned a photon whose encounter with the emitting sheet, or with the sheet immediately beside it, caused a finite recoil. The drive photons couple selectively to their assigned sheet. The heads and their supplies are external boundary sources. The specimen's account includes the incoming and outgoing radiation. The emitter learned neither the heads' positions nor the number, direction, or energy of their photons. All intended hits occurred, on laps one through seven. All ten laps entered the per-history score.

Each of the three specimens faced the same 18 driven schedules and one quiet schedule. These included weak pushes, strong isolated pushes, same-direction and opposite-direction doublets, and sequences of up to four. Eight pseudorandom schedules per material were reserved as a distinct comparison set, with their seed and distributions fixed before scoring. Across 54 driven histories there were 117 impacts in 104 distinct laps. These are deterministic test cases. Multiple policies and mesh refinements reuse the same drive designs.

Every instrument contained 128 optical subdivisions per lap. A material tap reflected 0.001/128 of the remaining probe energy. Each returning echo provided an opportunity to emit a detectable pulse pair. A store at the emitter paid 0.00000036 rest-energy units for each bright pair, including the initial anchor and ten lap endpoints. Its hard capacity was 0.00013. All policies included the optical backreaction and the same continuously operating weak taps. Only the additional bright pairs are included in the quoted token counts. Sensing, threshold comparison and switching have no separate modeled energy cost.

## What a source can sense

The prompt recoil input is the local, signed rapidity change delivered to the emitting sheet. In the simulation it is evaluated as log(q_after/q_before), where q is mechanical plus momentum divided by rest mass. Scaling both q values by the same boost factor leaves their ratio unchanged. An ideal local impulse transducer supplies this signal. Absolute velocity and drive identity are absent from the controller interface. The alternative bond input sums the rapidity transferred to that same sheet by its two adjacent dissipative material bonds. It excludes the direct incident photon impulse and the conservative elastic force. This is one specific material sensing channel.

All responsive policies emitted a bright pair at every sixteenth echo while quiet. An accumulated change of magnitude 0.025 activated a burst at every fine echo, maintained for 24 echoes after the last threshold crossing. The echo-polled policies tested the net change at each fine echo and cleared the accumulator. The prompt controller also tested for a crossing after each local mechanical or optical update. During a burst, a single change above 0.12 could produce another immediate mark. This permitted two opposite local collisions to mark their own locations. There was no trigger wire from a drive head. Emission used an existing local store and conserved momentum at the modeled interaction. The prompt response to a discrete, sufficiently strong impact had zero conversion delay by construction. For continuous transfer the numerical mesh sets the resolution of threshold crossing.

The additional prompt bond control was specified after the original comparison to separate the effects of polling and sensor choice. It fed the bond signal into the same prompt comparator, keeping every threshold and burst parameter. The rest of the listed policies and the count-matched comparison were specified before the original predictions were scored.

## What the receivers measured

The two receivers got a serial record of opposite-going pulse pairs with a lap boundary bit. They kept a pair only when each detector saw at least 0.005 of the initial probe energy. No record supplied an impact flag, wake flag, velocity, field, drive plan, or mechanical length. The path estimate for each lap was

$$
\widehat L=\sum_i\sqrt{\Delta u_i\,\Delta v_i}.
$$

Here the increments are differences between consecutive readings at each stationary receiver. The receivers have a common calibration. Constant optical offsets drop out. A separate calculation accumulated the sheet's path from its mechanical momentum, integrating du/q and splitting the quadrature at impulses. Optical predictions were written and hashed before comparing them to the mechanical values. All emitted pairs were detectable in the primary fine-mesh runs and the supplementary prompt bond run.

The formula uses the flat, one-dimensional Lorentzian interval in optical coordinates. The local changes and optical echoes specify when things happen in the instrument. The computation uses a null coordinate for numerical integration. Flat geometry, calibrated receiver scales, and the material plus detector laws are supplied inputs. The measurement concerns the path of the emitting sheet during ten laps. Reconstructing independent matter and light tick registers at a traveler/home reunion was a separate test. [L. Sriramkumar, Introduction to General Relativity, null-coordinate exercise](https://physics.iitm.ac.in/~sriram/professional/teaching/courses/at-iitm/igr-july-november-2022.pdf#page=9)

## Results

All errors are absolute relative deviations on the 0.00125 mesh. “All ten” requires every lap in a driven history to pass, including laps with no direct impact. “Reserved” counts only impacted laps in the eight reserved drive schedules per material. The reference path was recomputed separately for each physical source.

| Source policy | Pushed laps within 0.1% | Worst pushed lap | All ten laps passed | Reserved pushed laps passed |
|---|---:|---:|---:|---:|
| Uniform, 32 intervals per lap | 59/104 | 1.09844% | 20/54 | 39/56 |
| Bond transfer, poll at echo | 72/104 | 0.67767% | 30/54 | 45/56 |
| Total recoil, poll at echo | 82/104 | 0.55056% | 36/54 | 49/56 |
| Bond transfer, prompt | 85/104 | 0.31310% | 39/54 | 48/56 |
| Total recoil, prompt | **104/104** | **0.01069%** | **54/54** | **56/56** |
| Uniform, exactly the prompt recoil count | 45/104 | 1.62532% | 13/54 | 31/56 |

The prompt recoil unit used 81–224 pairs per ten-lap record. The regular 32-interval unit used 321. The quiet specimens activated zero bursts. The intentionally weak single and double pushes also produced zero prompt bursts and still met the error target. A sensor wake count does not uniquely determine how many photons hit the material.

The exactly matched uniform comparison was a second physical replay. For each policy and drive history, the uniform controller received only the corresponding total pair count. It spread the interior pairs as evenly as the optical subdivisions allowed. The 11 bright endpoints were identical in count. Across 171 matched runs, every controller spent its exact allowance. The maximum difference in the actual individual-lap path between prompt recoil and its count-matched uniform counterpart was 0.000353%. Other matched controls passed 41/104 pushed laps for both the bond-echo and recoil-echo spending levels.

In the cold 17-sheet opposite doublet, the two actual rear impacts were separated by 0.00295 cold widths of accumulated emitter path, about 0.145% of the affected lap. The prompt recoil controller emitted at both contacts. Its reconstruction error was 0.00274%. The prompt bond controller produced 0.11605%, the echo-polled recoil controller produced 0.14060%, and the count-matched uniform controller produced 0.43690%. This illustrates how the opportunity to react locally affects the reading even when the first bright echo arrives soon.

The most demanding pushed lap for prompt recoil was the sixth lap of a reserved two-impact history in the cold specimen. The mechanical path was 2.100389 cold widths and the recovered path was 2.100613. The largest absolute error after summing a full ten-lap prompt recoil record was 0.000933%. The largest sampled emitting-sheet speed across the primary fine runs was approximately 0.801c.

## Numerical and mathematical checks

The prompt recoil controller passed 104/104 impacted laps at both full resolutions, 0.0025 and 0.00125. In the selected finer subset at 0.000625 it passed 33/33, with worst absolute error 0.01079%. Halving the finer increment on that subset changed individual-lap reference lengths by up to 0.00546% and the reported prompt relative error by up to 0.00120 percentage points. The regular and bond-echo pass counts each moved by one between the full resolutions. A few signed deviations were slightly negative owing to numerical reference error. The hundredths-of-a-percent accuracy claim should be interpreted at that resolution.

Across the primary fine replays, the maximum absolute energy or momentum residual was below 7.5×10⁻⁹ model units. The local photon-reflection ledger closed within 4.5×10⁻¹⁶. A factor-1.25 boost of the whole setup on five cold-specimen schedules and four original policies preserved all pulse identities and detector decisions. The transformed optical-label differences agreed to 9.2×10⁻¹¹ cold widths and mechanical paths to 6.2×10⁻¹¹. The comparison includes physical backreaction from each policy's own pulse emissions.

There is also a conditional analytic accuracy bound. Over one unobserved interval let the local rapidity range be R, let q = exp(rapidity) lie between a and b, and use averages weighted by true path length. Its optical chord C and true path L obey

$$
1\le C/L=\sqrt{\langle q\rangle\langle1/q\rangle}\le\frac{a+b}{2\sqrt{ab}}=\cosh(R/2).
$$

The lower bound follows from Cauchy–Schwarz. For the upper bound, (q−a)(q−b)≤0 gives q+ab/q≤a+b. Averaging and applying the arithmetic–geometric mean inequality yields the stated result. Equal path lengths at the two extreme rapidities attain the upper limit. Thus a bound of 0.08944 (rounded) on the rapidity range, exactly 2 arcosh(1.001), would suffice for 0.1% chord accuracy. A threshold of 0.025 on net transferred rapidity alone cannot certify this range between polls. Two opposite impulses can give zero net change. The range bound is a mathematical criterion and was not used by the receiver to score the data.

Z3 returned unsatisfiable for five counterexample searches covering boost invariance of the sensed ratio, the pointwise and averaged upper-bound inequalities, saturation, and cancellation of reciprocal impulses. These are algebraic checks. Numerical trajectories and real material transduction are separate questions.

## Reproduction

Use Python 3, NumPy, pandas, Matplotlib, a C++20 compiler available as g++, and a system Z3 shared library for the algebra checks. The package contains raw ports, mechanical truth, predictions, SHA-256 commitments, individual scores, and the additional control's protocol. The primary drivers run independent material preparations in parallel. From the extracted directory run

```sh
export OPENBLAS_NUM_THREADS=1
python simulate.py
python matched.py
python receiver.py
python score.py
python formal.py
python check_frames.py
python bond_control.py
python figure.py
python verify.py
```

The strongest remaining assumption is the zero conversion delay of the prompt recoil transducer. A next test could replace it with a finite-mass internal sensor that must carry an excitation across a bond before paying for light emission. The measurable target would be the response distance at which the close doublets first exceed 0.1% under the same reserve.
