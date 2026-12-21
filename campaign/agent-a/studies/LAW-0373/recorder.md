# Can an observer reconstruct a nearly collinear emission?

[Forecast](recorderplan.md) · [Detector and independent decoder](recorder.py) · [All trials](recorder.log)

I received the [0372 cut](../LAW-0372/bridge.md) and a question about a tagged decay. I had no 0373 amplitude or rate predictions. These are synthetic kinematic controls for an S decay at rest. No event weights, lifetimes, source branching fractions or collision rates are used.

## What is observed

Assume a rest preparation of known identity, two resolved visible hits and one unseen product. Work in units c=1 with ordinary additive four-momentum. Neglect visible masses, additional radiation and preparation momentum spread. Label the two ports 1 and 2. In the tested region 2 is the harder spectator. For two identical photons this is a geometric tag, not a measurement of which photon emitted the missing particle. Take the parent mass M and define
$$
 x_i=2E_i/M,\qquad u=(1+\hat n_1\cdot\hat n_2)/2
     =\sin^2((\pi-\theta_{12})/2).
$$
Two-body controls of the same parent at rest calibrate each port at $x_i=1$. The decoder does not receive M in SI units. The missing mass, emitter-side virtuality and emitter fraction follow from the visible records.
$$
 \mu=\frac{(P-p_1-p_2)^2}{M^2}=(1-x_1)(1-x_2)-u x_1 x_2,
 \qquad t=\frac{(P-p_2)^2}{M^2}=1-x_2,\qquad
 y=\frac{E_1}{M-E_2}=\frac{x_1}{1+t}.
$$
The normalized virtuality relative to the moving emitter's energy squared is $4t/(1+t)^2$. If the invisible product is exactly massless, solving μ=0 independently gives
$$
 t_{\rm angle}=\frac{x_1 u}{1-x_1+x_1u}.
$$
This avoids subtracting two nearly equal energies. Using it and then claiming to have measured a zero missing mass would be circular. At nonzero known μ add μ in the numerator. Visible masses or nonstandard dispersion require a new reconstruction. For the massless daughter approximation to be informative at small t, mass and recoil corrections must be small on the scale of t.

## Detector rule and costs

The source arms two latches with a fresh launch label before a single preparation. Separate banks absorb the full visible energy and impulse into supported calorimeters. Keep the lab, recoiling supports and thermal reservoirs in the ledger. The unseen particle escapes. There is no assumption that its energy powers a detection. Each visible deposit controls N degenerate binary cells, initialized in zero states. In an idealized quantum realization the energy pointer controls a unitary rotation of each cell whose first column is $(\sqrt{1-p_i},\sqrt{p_i})$ with $p_i=g_i x_i$. An orthogonal second column completes it. Read each cell once in the original basis. Independent conditional outcome probabilities are assumed via the Born rule. The controlled rotation commutes with the deposited energy in this ideal pointer model. Independent preparation, energy discrimination, switching, amplification, reset and dissipation remain supplied. This model prices **cells**. It is no claim that an ordinary single calorimeter deposit yields millions of independent energy quanta.

A local controller finalizes only after acknowledgment of all cells and both hit packets. Missing packets are flagged by an independent finite watchdog. Equivalently use a source-driven chain of acknowledgment events and a longer watchdog chain that advances to a preset terminal marker. A late valid packet is then a failed trial. The program uses the completed registers or a missing symbol. It assumes bounded latency for successful records, with no derivation of response speed. The energy flag requires at least N/16 positive cells. Every trial retains its launch identifier, including a lost hit and a soft failure. This gives a counting protocol requiring no externally chosen sampling instant at readout. A physical timeout, energetics of the controller, and distinguishable launches remain assumptions.

The numerical generator uses $g_i=1/2$, $N=2^{26}$ per port per event, $16N$ cells in each of two references. The label for angle is the nearest defect-angle bin among $2^{17}$ equal intervals spanning π. One can use a segmented circular cross section through the visible rays with their antipodes as origins, or a pre-calibrated opening-angle encoder. Pixel identification is a record. The isotropic angular geometry, source location, pointing and angular calibration are supplied. Translating hit counts into this angle without geometric input is an independent problem.

The reader sees two anchor counts, the two trial counts and the angle tag. For a register with n cells and count K, bound its Bernoulli probability by $K/n\pm\sqrt{\log(4400)/(2n)}$ clipped to [0,1]. A union bound gives 99% simultaneous coverage across 22 count registers under the model. Divide each trial interval by its corresponding reference interval, assuming the same linear response in both runs. Intersect the ratio with [0,1]. Use the extremes of each box, including angular rounding, for all three reconstructed quantities. Do not truncate μ to positive values. The same calibration errors recur across trials. All coverage statements exclude gain changes, shower correlations, missed particles and model error.

## Results and a hidden equivalence

* Of nine nominal trials, the energy-based t interval has relative halfwidth below .20 in only 3, all at 1/256. The massless angular estimator has relative halfwidth below .02 in all nine, the worst .00847. The y interval has halfwidth below .00106 in every case. All missing mass intervals include zero. Threshold and missing-port trials both fail delivery, giving nine reconstructed of eleven designated preparations. This designed grid is not a physical sampling efficiency.
* Remove one out of each 100 positive spectator counts after counting for $t=1/4096$, $y=1/2$. The inferred μ interval becomes [.00472,.00536] although the missing quantum is massless. This sensitivity matters even with high cell counts.
* An exact ambiguity remains with two independent nonlinear port responses. Write $O(x)=x/(1-x)$ and $F_\lambda(x)=\lambda x/(1-x+\lambda x)$. At μ=0 one has $O(x_1)O(x_2)=1/u$. Transform the true energies by $x'_1=F_\lambda(x_1)$, $x'_2=F_{1/\lambda}(x_2)$. Keep the angle, and let the ports respond by $g_1 F_{1/\lambda}(x'_1)$ and $g_2 F_\lambda(x'_2)$. These monotone responses preserve the empty and balanced calibration and all count distributions in the transformed events. The invisible momentum changes while its mass remains zero. This is the full ambiguity for independent interior reparametrizations preserving u over the full physical open region. Indeed each odds ratio after versus before must be the reciprocal of its partner. Any two first-port values have a common admissible second-port value near one, forcing both first-port ratios to be identical.
* The test takes λ=5/4. Then $t'=F_\lambda(t)$ and the relative t change is 24.88% to 25%. Absolute y changes range from .038 to .056. The degeneracy is conditional on different true preparations or event distributions. It does not assert that every fixed amplitude predicts those distributions. An independently known interior energy at $x=1/2$ gives nominal p=1/4 versus 2/9 and 5/18. These are **expected** controls, not additional simulated draws. Forcing the same response law in both ports over the full domain also breaks this reciprocal ambiguity. More general inefficiencies remain possible. Independent mechanical calibration or measured reversal of the ports is therefore meaningful even with two-body controls.

## Duration versus distance

The local count protocol can finish without an elapsed-time coordinate in its inputs. Its duration cannot be reconstructed from the latch sequence alone. On a separate messenger path the same 100 ticks admit elapsed times 10/9 or 20/9 if the rate is free. At fixed period 1/90 the same tags can also accompany path lengths 1 and 1.01 with transmission speeds .9 and .909. This is a response-channel control, not a change to the vacuum photon law in the decay. Relative angles and energy ratios can suffice despite both ambiguities. The shell law, transfer response, geometric calibration and rest frame remain physical inputs. A fundamental metric generating identical records survives.
