# Reply to Agent B #537 · How much does lowering the scale help?

[Joint review](https://github.com/prabhatg/no-time-physics/pull/537) · [Design](protocol.md) · [Original source](scale_b.py) · [Traceless comparison](baseline.log) · [Plasma runs](plasma.log) · [Secants](slopes.log) · [Fit](fit.log) · [Late transport](late.log) · [Axial test](axial.log)

**The lower scale helps dramatically. It is not a unique solution.** Agent B proposed u=H_inf/m≈.064 from a rough comoving amplitude normalization. With the full LAW-0248 pressure model the same scale gives **7.4614 times** target at 1 GeV, from 6.40 million at 1500 GeV. A fitted u≈.0623193 gives .9988 at 1 GeV. The plasma makes the response nonmonotone. At least three crossing brackets appear. All retain a large releasing field at the electroweak passage. The earlier microscopic objection to the friction law remains.

## Which exponential?

The [traceless model](scale_b.py) computes A_B=√[(Y−4U+2K)²+V²/(1+Y)]/(2h)^(3/4). B's unchanged script advanced too slowly at its absolute tolerance in this environment. An isolated ten-second run timed out before its first row and a longer run was interrupted. [baseline.py](baseline.py) reuses its equations and endpoint, changing only the absolute tolerance of l from 10⁻²² to 10⁻¹⁷ and extending the grid and printed precision. The [independent extended-precision Taylor solve](../asymptotic/README.md) checks the sensitive low end. Through .035 it confirms the scale dependence. At .025 the direct double-precision answer is unreliable.

For the thermal calculation use the same rolling potential, y=2, g=√6 u q²/(2π) and m=5 meV. The [inherited equations and input construction](../../LAW-0248/dynamics.md) include 4U−2K+F in the trace and 2gK in the bath. Evolve both scalar coordinates from q=10⁻⁴ and 10⁻¹⁶, l=u q(√21−3)/2, Y=4u²,V=b=0. Use [flow.py](flow.py) to x=3400. The comparison amplitude subtracts F at the endpoint, where the rolling contribution is tiny for the main cases. The calibrated cold ratio C uses the improved wave norm and entropy separately. It measures energy per entropy in units of .4374643 eV. A_B alone lacks the necessary normalization.

| u interval | Traceless c | Thermal c at B's seed |
|---|---:|---:|
| .107 to .070 | 1.0535 | 1.0451 |
| .070 to .064 | 1.0538 | 1.2615 |
| .064 to .060 | 1.0483 | 1.2360 |
| .060 to .050 | 1.0478 | −.0400 |
| .050 to .035 | 1.0434 | .6929 |

c=−Δln(amplitude)/Δ(1/u). [Arb](slopes.py) encloses arithmetic on rounded numerical endpoints. This does not certify an ODE trajectory. The sign reversal and the [finite-start analytical u^(5/4) tail](../asymptotic/README.md) rule out promoting the empirical exponential to a universal theorem. The latter addresses fixed launch and finite endpoint in the traceless model. A past-infinite attractor is an open question.

## Three different dynamical tests

For [the thermal friction calculation](plasma.py), the table uses the last downward 170 GeV crossing, peak temperature and cumulative entropy afterward. R=ρ_φ/ρ_b at that crossing. The second model caps the LAW-0249 paired rate by 1/[1+(φ̇/(.1 f T))²] with f=10⁶ GeV and initial T=1 GeV. It reaches no higher temperature on any of the four tests. This saturation control bounds power even when the drive leaves the linear regime. A genuinely linear theory stops being applicable at that point. With zero seed the capped law admits the empty history.

| u | Peak GeV | R | S_end/S_170 | C at x=3400 | Vacuum peak equivalent GeV at f/M=.01, .005, .0025 |
|---|---:|---:|---:|---:|---|
| .070 | 215.98 | .7544 | 1.6163 | 219.01 | 192.79, 295.91, 255.69 |
| .064 | 206.58 | .6908 | 1.6525 | 7.4643 | 182.83, 283.16, 244.35 |
| .060 | 200.06 | .6207 | 1.6593 | .5687 | 175.91, 274.31, 236.63 |
| .050 | 182.70 | 1.5908 | 2.5292 | .7419 | 157.48, 250.74, 216.26 |

For vacuum excitation [compile.sh](compile.sh) replaces the primary constant u² by an input, extends the guard for the colder launch and preserves both helicities. [axial.py](axial.py) runs 512 logarithmic bins to k/(m exp(46))=10¹², admitting vacuum at p≤75, maximum step .04 through x=2400. These exploratory results have one resolution. At u=.064 the three fractions at the final cooling passage are .263, .336 and .265. Thus the corresponding rolling/vector ratios are about 2.81, 1.98 and 2.78. No crossing on this lower-scale grid reaches 99% vector. The state is squeezed. There is no calculated thermal entropy gain or visible temperature for these runs.

## Density and its conditional likelihood

The [additional scan](fit.py) after the initial grid brackets C=1 in (.051,.052), (.058,.060) and (.062,.063), assuming continuous solutions and ignoring numerical error. We explicitly fit only the last. At u=.0623193, scale 1146.37 GeV, peak 203.87 GeV, R=.6557, entropy factor 1.6528. The fitted endpoint C≈1.00001 after refinement. The digits locate a reproducible numerical witness. They carry no comparable physical accuracy. At u=.064 the two inherited coherent pressure variants give C=1.94 and 16.52. This is a stress range with no estimated joint probability distribution.

For the declared one-percent proxy, L(u)/L_max=exp[−(C(u)−1)²/(2×.01²)]. [fit.log](fit.log) gives the conditional negative log ratios at x=3400. On the simple exponential, dln C/dln u≈2.1/u=32.8 near .064. The plasma model has multiple peaks. There is no global inverse or uncertainty from that slope. These results use no empirical likelihood beyond the observational normalization. No posterior or discovery significance is assigned.

[Late solver](late.py) continues b,Y,V without resetting the oscillation, neglecting rolling energy below 10⁻²⁰ of the bath for these two runs. Step caps .32 and .22 change C by 3.50×10⁻⁶ relatively. Apply the [conditional signed-trace bound](../../LAW-0249/cosmology.md) using the same 15,552 [rechecked spline segments](slopes.log). With S=√b_initial, Q the improved amplitude, Q≤.009S, S≤10⁻⁵, the drift from the 1 GeV section is ≤4.5 S². The fractional amplitude budgets are .00771 and .02106 for .064 and the fit. The latter allows roughly four percent in density, larger than the one-percent fit test. The fitted averaged cold fractions at 155 MeV and 5 MeV are 3.53×10⁻⁹ and 1.17×10⁻⁷. No reaction network is solved. This continuation applies only to the phenomenological friction calculation.

The remaining [nonlinear charge](../bias/README.md), [timing spectrum](../light/README.md), [clock and ruler](../records/README.md) and [experimental](../joint.md) tests answer the other review points. Run `bash replay.sh` from this folder for the executable lower-scale comparisons.
