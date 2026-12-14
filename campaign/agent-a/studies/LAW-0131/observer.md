# A decision after launch and before the interaction

## Information and causal order

A single local fork releases F₁ and G toward opposite ends of a folded length-32 guide. Both ends terminate at one order latch through matched directional couplers. Use the unfolded coordinate x, F moving left from 32, G moving right from 0. One injection leg includes a hidden 1/4-unit detour. Reverse the apparatus by reflecting x and exchanging the port labels. A calibrated physical length is assumed. A fold also opens possible shortcuts outside the guide.

The passage of F₁ through the issuing gate enables a two-position energy selector. One bit chooses the stored energy for F₂. The gate makes a protected copy of the predicted first exit and waits for its acknowledgement before enabling F₂. The [policy](observer.py) reads only the selector and orientation. It does not write the selector or the detector settings. The energy bit can be preloaded. Its unpredictable creation is not required. This is a conditional forecast from a local cause of the future event. The decision is more constrained than the [parent](../LAW-0130/observer.md) route test because both original packets have already entered.

A passive path or finite contact separates F₂ from the tail of F₁ by g=1, 2 or 3 length units, including the write. Packet lengths and detours are initial apparatus resources. The evaluator uses t for the field dynamics and the proof of order. The policy receives no timestamp, elapsed duration, speed, oscillation count, future tag, detour, hidden gap or threshold crossing. A common release is an explicit synchronization resource. No guarantee is made for independent unbounded launch offsets.

## Forecast and readout

Let H=1 for high and 0 for low. Predict F₁ first for high and G first for low. The energy budgets and [solution](scattering.md) give the bare exit times

$$t_F=32+d_F+9/4,\qquad t_G=32+d_G+3(1+H)/2.$$

Their difference is $3(2H-1)/4+d_G-d_F$. Its absolute value is either 1/2 or 1. A differential disturbance bounded by 1/4 cannot reverse the answer. This includes detector, path, launch and comparator errors in aggregate, beyond the enumerated detour. A shift of both response times cancels. The copy locks by the F₂ start, bounded above by 7.25 in evaluator units. In the common model the earliest main response comes after 33. This timing check relies on the release interlock, with no external stop event.

**Physical triggers.** One directional tap on each outgoing leg at 4 and 28 extracts an eighth of each packet's energy, after all crossings. The remaining flux is 7/64. Reaching a deposited energy of 1/8 therefore takes 8/7 for both packets. The earliest F₂ cannot replace F₁ in the primary latch. A separate flag certifies receipt of F₂. An end-of-packet marker or routed contact must identify the separate packets. A single latch that can only report one event would be insufficient.

**Second prediction.** The outgoing G tap at 28 has flux 1/64. A separate reference branch shares the G injection detour, then traverses $28+9/4$ with flux 1/64 for a nine-unit duration. Both local integrators trigger at 1/64. High predicts the reference triggers first. Low predicts G triggers first. The margin is 3/4 for either setting. The internal latch returns its own recorded order along a causal path, without comparing distant timestamps. The extra branch is a paid propagation reference. It is excluded from the primary decision.

**Strongest probability claim.** Conditional on a valid launch, the specified common action over the sampled amplitudes, intact records, no unmodeled delay beyond the guard and the stated thresholds, the probability of a correct first response is one. The [enumeration](orders.csv) includes both energy settings, both detours, three gaps and both orientations. All 24 agree. This is exhaustive logic for the declared choices. The [48 guard cases](scores.csv) add both disturbance endpoints. A fixed output port wins 12/24 on the primary set. An arbitrary scheduler may interleave independent updates so long as the local receiving order is respected. A latch induction preserves the first click under arbitrary later clicks.

| Control | Main correct | Internal correct |
|---|---:|---:|
| Determinant, absolute energy trigger | 24/24 | 24/24 |
| Main front detector | 24/24 | 24/24 |
| Main half-packet or full-packet | 12/24 | 24/24 |
| Free main guide, same bypass | 12/24 | 12/24 |
| Separate F₂ species | 12/24 | 12/24 |
| Only terminal electronics imitate the law | 24/24 | 12/24 |
| All timing contacts track the setting | 24/24 | 24/24 |
| Flip the setting after forecast and before emission | 0/24 | 0/24 |

In the fractional controls the longer G packet needs 4.5 or 9 time units, while F₁ needs 2 or 4. This reverses the low-setting prediction. A half-unit F-only delay creates six ties. A two-unit F-only delay leaves half correct. These results are for the new three-pulse experiment. The earlier two-pulse full-absorption failure remains [unchanged](../LAW-0130/collision.md).

A material control uses a second transducer with assumed gain 3/4 on G. A known isolated-pulse calibration adjusts its pointer threshold from 1/8 to 3/32 for the same deposited energy. This retains every margin. Keeping the original pointer threshold instead adds 8/21 differential latency, preserving the sign alone but exhausting the guaranteed disturbance budget. Saturation to gain 1/2 reverses the low cases. [Controls](instruments.csv) are exploratory effective sensors. No specific material was measured.

## Failure budget

[Exact scores](scores.csv) enumerate 456 configurations with 256 binary preparation and status assignments each. The following fractions are per original attempt on the primary model. Only the first applicable failure is counted. Launch succeeds with .95, memory and reporting each with .98, three main records and two internal records each with .90, independently. Losses here are **post-interaction erasures**. Losing F₂ before collision changes the target, so one cannot extrapolate these numbers to arbitrary propagation losses.

| Outcome | Fraction |
|---|---:|
| Launch failure | .05 |
| Neither F₁ nor G reported to latch | .0095 |
| Exactly one main race click | .171 |
| Missing F₂ after two race clicks | .07695 |
| Forecast revoked after three records | .013851 |
| Terminal report lost | .01357398 |
| Main verified correct | .66512502 |
| Main verified wrong or tied | 0 |

The main verification factor is $.95(.9)^3(.98)^2$. Requiring both additional internal records leaves **.5387512662** jointly verified. The extra .1263737538 is a subset of the main successes. For the odd-parity rival, main success falls to .498843765 and verified error is .166281255. These are exact probabilities under the stipulated loss model. Silence cannot be converted to a failure bit by the observer without another signal. The evaluator can identify absent records. A missing completion token leaves a physical run unresolved.

## Inventory and limits

Use storage 177/64 in unit area. The main pulses spend 15/8 or 21/8. The bypass spends 9/64. The low case retains 3/4 in storage. Taps take one eighth of each main energy, leaving seven eighths for terminal loads. These outputs and any passive dumps account for the incoming packet energy. A terminal electronics failure leaves that debit intact. In the no-launch branch assume storage retained. Each impulse of a separated pulse has magnitude equal to its energy at unit speed. For a straight bypass toward +x, include an extra reaction −9/64 at launch and opposite absorption later. Direction changes transfer momentum to support fixtures. The main reactions are in [the scattering ledger](scattering.md). A finite free support of mass M recoiling with momentum P would additionally need $\sqrt{M^2+P^2}-M$ under the relativistic assumption. The fixed-guide model omits that work and modal distortion.

The selector, oriented port labels, blank forecast, directional couplers, pulse tags, matched absorbers, internal report wire, protected latch and reset mechanism are physical resources. Their detailed Hamiltonians and reset heat are open. An ideal zero-through-delay splitter is assumed, with deviations counted against the guard. Retention is an explicit assumption. A reversible history with an erased forecast cannot count as verified. This is a clock-free **input** to a finite decision. Its implementation still uses preparation, causal sequencing and fields whose equations contain t.
