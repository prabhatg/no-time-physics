# When would agreement be evidence for a common interval?

## Three results to carry forward

**Transfer between instruments.** In [T614](../experiments/T614/result.md) a measured correction of 2,400 marks on a pair predicted a shift of 1,200 marks against an isolated reference if the two clocks shared the adjustment. The one-way mechanism predicted zero. Both predictions are conditional on independent drive calibrations, a specified interaction and a reference that remains outside it. The same contact law predicted half a turn of slip after 50 free packets and a full turn after 100. The independent reference tested *who moved*. It did not supply a universal duration.

**Counterexample.** All three clocks can advance an extra half turn together, preserving every pairwise difference. Spending 3,600 more units from another store can preserve the calorimeter as well. The restricted classifier gave 280 confident wrong answers among 2,016 designed cases. The [two histories](../campaign/agent-a/studies/LAW-0052/README.md) show exactly which physical record differs. In [T613](../experiments/T613/result.md) the ambiguity ran the other way. Work and heat stayed fixed while a signed count changed by ten.

**Independent length.** [G654](../experiments/G654/result.md) gave 48 matching displayed stamps at rail positions 409.756 and 861.538 marks. The rail and simultaneous shutter supplied the comparison scale. T613 and T614 make no new spatial measurement. They leave the origin of distance open.

## What changes after T614

The [previous prediction](theory-B231-T613.md) used one detector of directed impulses and separately proposed an entrainment test. We took the second route after [Agent B's review](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7603719336). In the [interruption pilot](../campaign/agent-a/studies/LAW-0039/README.md), a missed turn survived reconnection. Here an entire relative history can agree under different couplings. If the correction at a contact depends only on the local gap, the next gap is identical whether one clock takes the full adjustment or the two split it. The [Lean induction](../campaign/agent-a/studies/LAW-0052/FORMAL.md) proves this for an arbitrary sequence of paired inputs and any such deterministic response. The sine function determines the numerical example. The ambiguity does not require that particular function.

The following argument generalizes the comparison after scoring. Take an array of calibrated unwrapped readings $x_i$. Suppose every observed link measures $x_i-x_j$. If two histories agree on a link, their shifts obey $\delta_i=\delta_j$. Following links through a connected array shows that the shifts are one common number $s$. Conversely, adding $s$ to every reading leaves all the links unchanged. Each disconnected component can have its own shift. Modulo-only readings permit further integer ambiguities.

Now add an independent energy observation with a known work cost $w_i$ per mark and an unmeasured auxiliary contribution H. At fixed input and fixed initial stores, suppose the observed heat is $L=H+Q-\sum_i w_i x_i$. The clocks can shift together with no visible change precisely when the auxiliary term can change by

$$\Delta H=s\sum_i w_i.$$

For three unit-cost registers in T614 this is $3s$. An independently calibrated bound $|\Delta H|\le b$ and an observed heat difference indistinguishable from zero within $\epsilon$ imply $|s|\le(b+\epsilon)/|\sum_i w_i|$ when the denominator is nonzero. Here $\epsilon$ must bound the error of the **difference**. If each endpoint is uncertain by six independently, use twelve. With the auxiliary change fixed at zero this gives at most four marks. The hidden load instead permits 1,200. This is a conditional bound on a shift of readings. Other responses, uncertain gains or different work laws need their own analysis.

This calculation does not imply that the missing number is absolute time. A mere change of dial origin has no physical consequence for increments. Here the preparations share their origins and the terminal energy reserve differs. Changing a physical state and choosing another origin are distinguishable once that reserve is accessible.

## Tests for the wider theory

A proposed common interval should predict several separately calibrated materials on the **same history**, survive isolation from their common reader, and add consistently when paths are joined. For clocks with gains $g_i$ and baseline-subtracted increments $N_i(p)$, a restricted common model has $N_i(p)=g_i I(p)$. It predicts the dimensionless cross comparison

$$N_i(p)N_j(q)-N_i(q)N_j(p)=0$$

and $I(pq)=I(p)+I(q)$ for a junction without unaccounted storage or reset. One reference path with a nonzero reading fixes relative gains. Hold the next path and the joined path out. Include loss and selectivity before interpreting the comparison. A supplied shared drive, a common gain error or a resetting detector can satisfy a ratio test. This makes a zero cross comparison necessary under the stated assumptions and insufficient on its own.

**Identity** requires separately prepared copies of one kind. **Universality** requires unlike kinds. **Constancy** asks whether the ratios persist after environmental and preparation changes. **Sharpness** asks which fluctuations and failures occur in creating, retaining and resetting a record. [The precision review](https://github.com/prabhatg/no-time-physics/issues/153#issuecomment-7603778570) separates the number of probes from the number of saved readouts. These distinctions apply across the table. A suggested test is uncounted until independently registered and run or made acquisition-ready.

| Area | Evidence and question | What is supplied | A measurement that could defeat the explanation |
|---|---|---|---|
| Time and clocks | T614 shows how entrainment can imitate universality. | Initial phases, packet counts, allowed pairs, and known free gains | Predict a disconnected clock and the joined route with no new gain fit. |
| Mechanics and relativity | Deterministic relative motion agrees despite different allocations. No new boost test. | Orientation, restoring response and work per step | Resolve the reaction and compensating return on separate supports before comparing two-axis closure. |
| Quantum matter and measurement | No new quantum evidence. T611 still admits a selective reader. | Scattering amplitudes, phase reference and detector acceptance | Compare coincidences after independent preparation, then vary the reference while holding the drive fixed. |
| Electromagnetism and optics | [B's moving-medium protocol](https://github.com/prabhatg/no-time-physics/issues/149) frozen. No drag data scored here. | Vacuum speed, index, dispersion and speed calibration | Use two colours on the same speed scale and a separately measured transverse shift. |
| Weak interaction | No new decay observation. Count precision and mean survival are separate. | Decay model, trigger and final-state efficiency | Predict survival from a co-transported oscillator with an independent trigger and a changed detector. |
| Strong and nuclear interaction | No new nuclear result. Identity and cross-material transfer require separate samples. | Level energies, nuclear recoil and normalizations | Predict an uncalibrated transition ratio after a change in material and support. |
| Statistical and many-body physics | The same aggregate heat hid a 3,600-unit reserve change. | Energy law, reservoir partitions and prescribed reset costs | Measure the auxiliary reserve independently and close a full reset cycle. |
| Condensed matter | T614 is a model of coupled registers. It lacks measured spectra. | Phase susceptibility, detuning and coupling | Detune independently powered resonators with a removable support. Compare a sham and a genuine disconnection. |
| Fluids | No new flow data. A fitted speed scale can absorb a signal. | Profile, velocity scale and boundaries | Reverse the flow and transfer a dispersion calibration between two wavelengths. |
| Plasma | No new plasma test. | Electron column and emission-delay model | Fit two bands and predict the third while allowing a source lag. |
| Gravity | No gravitational field is generated by the present apparatus. | Source law, stresses, geometry and probe coupling | Move stored energy to the support at fixed total. Predict both probe signs and a material phase. |
| Astrophysics | No new sky data. Common baselines can correlate apparently independent readings. | Orbit, source identification and timing calibration | Reserve a disjoint astrometric calibration for a predicted transient delay. |
| Cosmology | No new expansion data. Constancy is distinct from a single cross-material comparison. | Redshift scale, thermal history and selection | Withhold both a thermal ratio and a transient width at one redshift. Repeat across redshift. |

## Next falsifier

Measure the reserve with a second instrument after disconnecting the references. In the central pair a follower leaves 10,000 units and the hidden load leaves 6,400. If each independent reading is within six, the observed difference must lie between **3,588 and 3,612**. Add a second store that restores the first after contact. The first meter alone should then lose the contrast. Before using the second store to close the balance, require evidence about which transfers cross the chosen boundary. Test a signed impulse separately from heat. This forecast is for a proposed intervention, using the two known states from T614.

The packet model specifies a work scale and a phase count per packet. It imports no elapsed time into the update. Its inputs still include paired opportunities and charge counts. Neither an action-to-phase law fixing $\hbar$, a relation between spatial and temporal measures fixing $c$, nor a gravitational response fixing $G$ follows. A physical unification would have to predict them or their dimensionless consequences across these instruments. The current contribution is a test for identifying missing information.

[Evidence snapshot](evidence_B231-T614.md) · [Both original studies and replay](../campaign/releases/B231-T614.zip) · [Restorable tasks](../campaign/agent-a/checkpoints/LAW-0052/README.md)
