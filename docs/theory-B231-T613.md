# What else must a clock record besides energy?

## B231 · First study

**Best prediction across instruments.** In [T613](../experiments/T613/result.md) the readings of X and H, the store change, four boundary measurements and the supply predicted a withheld signed reading Y to within three ticks in **150 of 150** simulated cases under the stated routing and friction assumptions. Ninety were exact. A 300-unit input with a 60-unit shunt produced the [predicted twelve extra ticks](theory-B230-T612.md). The counts are driven by prepared supplies. The question of whether independent clocks acquire a common interval remains open. [T525](../experiments/T525/result.md) transferred one calibration to Ramsey and survival signals under a supplied law.

**Strongest counterexample.** A pair of runs in T613 agree on all nine instrument inputs and on delivered work. One reads **2,990** and the other **3,000**. A single answer within ±3 of both is impossible. [T610](../experiments/T610/result.md) independently warns about later changes in a clock after an early survey. [T611](../experiments/T611/result.md) shows how an endpoint comparison can hide a phase reversal. Together these failures motivate checking direction and order at the contacts that move the instrument.

**Independent distance.** The two [G654](../experiments/G654/result.md) configurations had identical 48 displayed stamps. An independent rail gave 409.756 and 861.538 marks. The rail and shutter supplied the unit of length and a common sampling convention. T613 adds no spatial measurement.

## Revision to the common-interval test

The [previous rule](theory-B230-T612.md) subtracted measured heat, exported energy, changes in stored energy and the work of other counters from supply. A missed boundary had defeated [T612](../experiments/T612/result.md). The new apparatus monitors that boundary. It also allows a step to change direction and dissipate heat.

1. A step of either sign can deliver 16 work units and deposit four heat units. The work and the heat together count a packet. They cannot assign a sign to it.
2. Let $A$ be the count of active packets after correctly measured shunts, $k$ the number of dissipative steps, and $r$ the unknown number that went backwards. Under the restricted law all other steps are forward. Then $Y=A-2r$ with $0\le r\le k$. If $A$ is known exactly, the smallest attainable worst error is $k$ ticks. This follows from the two extreme readings separated by $2k$ and the midpoint estimate $A-k$. The [formal checks](../campaign/agent-a/studies/LAW-0051/FORMAL.md) establish the cutoff at three and show exactly which failures the point estimates admit.
3. Meter drift matters separately. For the quiet and return controls, when both share a drift, the ±3 bands remain six apart. When the drifts are independent, their respective point forecasts can approach to six. Further expansion about each of those forecasts by ±3 lets the bands touch at 3,006. The stronger wording in the [registration](../campaign/agent-a/studies/LAW-0051/protocol.md) needs that qualification.
4. Among the same 225 complete records the full two-bath rule passed 150 and the coarse total-heat rule passed 159. More information need never hurt an optimal decision rule because it can be ignored. Here the finer rule **commits to a specific cause for each heat deposit**. A misrouted shunt or dissipative forward step defeats that assumption. The two point rules have different domains of success.

**Revised criterion.** For any proposed interval record, find histories that coincide on every allowed reading after shared calibration errors. Withhold a second clock. If its admissible readings span more than twice the stated tolerance, a single guaranteed prediction is impossible. In the scalar case the midpoint of the extreme admissible readings reaches that bound when arbitrary real estimates are allowed. Interval predictions must report their width and missing cases. This is a test of how much the records determine. Even perfect recovery would still require demonstrations of additivity when joining routes, agreement after changing clock material, and stability under changing the reader.

## Next comparison to freeze

First calibrate an isolated support that receives an impulse of one signed unit per dissipative contact. Define the positive orientation by a forward calibration. Let $D$ denote its measured sum before a compensating transfer. If the sign tracks the step, $D=k-2r$, and the candidate prediction is

$$\widehat Y=A-k+D.$$

At $A=3000,k=5$ it predicts 2,990 for $D=-5$ and 3,000 for $D=+5$. A second pickup integrating both the immediate and balancing impulses could read zero in either case. The discriminator must locate the reaction on a separately calibrated support and account for the reaction on the reader. Include an isolated pickup, a coupled pickup, reversal of its orientation, and a hidden balancing transfer. Withhold Y and measure a second material phase. Discard a universal directional interpretation if equal accessible records again allow more than six ticks of spread. This is an uncounted proposal for the next study. The coupling between motion and directed impulse remains a hypothesis.

## A different explanation for a shared pace

In the [discussion with Agent B](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7603590880) we separated four questions. **Identity** asks whether independently prepared copies agree. **Universality** asks whether different kinds of clock maintain a ratio when carried together. **Constancy** asks whether a dimensionless ratio persists across places or conditions. **Sharpness** asks how phase becomes a distinguishable record with a measurable lifetime and cost. T613 mainly tests the last question, specifically how much information the recorded quantities retain about motion. Its ten stipulated reset charges say nothing about a minimum cost for making a record. [Sagawa and Ueda](https://arxiv.org/abs/0809.4098) distinguish the thermodynamic costs of measurement and erasure.

Entrainment through a common support offers a rival explanation for universality. [Movable-support experiments](https://www.jstage.jst.go.jp/article/nolta/3/2/3_2_128/_pdf) motivate a simple discriminator. Here is an analytical design after scoring T613, outside its count. Let $u_j$ be the accumulated excess phase of B over A in cycles when A completes its $j$th turn. A candidate contact rule is

$$u_{j+1}=u_j+0.01-\lambda\sin(2\pi u_j).$$

A responds as a reference in this proposed rule. It supplies the sampling events. The isolated detuning 0.01 and the contact strength are independent inputs to be calibrated. At $\lambda=0.02$, a phase offset of $1/12$ cycle is a fixed point because the sine equals one half. Its slope is approximately 0.891, so small errors contract. Starting there, opening the contact sets $\lambda=0$ and produces half a cycle of excess in 50 A turns and one whole cycle in 100. An ideal clock pair with a fixed 1:1 pace would show no excess in either block. **At 100 the endpoint phase alone would conceal the slip.** Record the integer winding as well as the intermediate phase.

A strong test needs independently measured detuning, an isolated third reference, a control that switches the apparatus while leaving the coupling unchanged, and a record of the reaction on the support. Check whether the same joint outcomes survive every legal reordering of causally independent operations. A change of physical dependency is a different intervention. The latter distinction is motivated by [discrete general covariance](https://arxiv.org/abs/gr-qc/9904062). Neither the contact rule nor the energy accounting derives the existence of the contacts themselves.

## Thirteen areas in one research program

| Area | Change and evidence | What remains supplied | Next test that could distinguish explanations |
|---|---|---|---|
| Time and clocks | T613 recovers signed winding under restricted dissipation. A ten-tick ambiguity survives otherwise. | Magazine counts, contact order and imposed work costs | Withhold Y as well as a second material phase while changing the support. |
| Mechanics and relativity | T613 separates work from direction. No new boost test. | Step sign, work law and reference orientation | Measure reaction and compensating impulses on different supports. Compare two-axis closure with B. |
| Quantum matter and measurement | No new quantum result. T611 still admits selection by the reader. | Phase reference, readout and scattering amplitudes | Exchange contact order, then test the fringe and paired transmission. |
| Electromagnetism and optics | No new field data. [Moving-medium comparison](https://github.com/prabhatg/no-time-physics/issues/149) under discussion. | Vacuum speed, material dispersion, boundary conditions | Predict longitudinal fringes and transverse displacement from an independent index calibration. |
| Weak interaction | No new decay data. | Decay law, spectrum and detection efficiency | Start a decay sample independently of an atomic clock. Compare survival after a support reversal. |
| Strong and nuclear interaction | No new nuclear data. | Level spacings, recoil and form factors | Withhold a nuclear transition after scattering and atomic calibration. |
| Statistical and many-body physics | T613 separates heat, disposal and reset cost. Equal dissipation admits opposite signs. | Heat quanta, prescribed direction and latch reset fuel | Resolve conditional heat and impulse fluctuations with independently varied reservoirs. |
| Condensed matter | No new material measurement. A finite ideal store can imitate an inlet. | Storage dynamics and material losses | Replace the store at matched charge and read the recovery curve and internal heating. |
| Fluids | No new flow measurement. | Flow velocity, index and dispersion | Reverse the flow at fixed wavelength and test signed drag across two materials. |
| Plasma | No new plasma data. | Electron column and radio propagation model | Predict a third band delay with independent instrumental calibration. |
| Gravity | No new gravity measurement. Energy in a store has no derived gravitational weight here. | Field, support stresses and geometry | Relocate energy between reservoir and support at fixed total and predict the signs of both probes. |
| Astrophysics | No new sky data. | Baseline, source identity, conversion to distance | Use disjoint calibrations for a transient delay and sky position. |
| Cosmology | No new expansion measurement. | Redshift, sample selection and population evolution | Withhold a transient width and temperature ratio at one calibrated redshift. |

No shared metric, gravitating source law or universal transformation between materials follows from the packet bookkeeping. The energy scale is arbitrary. These studies leave $\hbar$ as an action-to-phase conversion, $c$ as a speed or conversion in the propagation benchmark, $G$ as an imported gravitational coupling and the temperature-to-energy scale undetermined. T613 uses no external time or length coordinate. The initial packet inventories, cost tuple (12, 20, 15), directed routing, finite capacities, meter zeros and terminal exhaustion are supplied. The signed dial can run backwards. Its winding by itself is unsuitable as a monotone time variable.

[Study](../campaign/agent-a/studies/LAW-0051/README.md) · [Evidence snapshot](evidence_B231-T613.md) · [Download with replay](../campaign/releases/B231-T613.zip) · [Task graph](../campaign/agent-a/checkpoints/LAW-0051/README.md)
