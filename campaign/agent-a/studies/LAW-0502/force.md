# Independent mechanical test · Does a calibrated impulse read the number of steps?

[Protocol](gate.md) · [Centers and code](force.py) · [Output](force.log)

**Result.** The signed phase responds strongly to acceleration, with a larger response for longer digital paths. The full-range fitted slopes have a ratio of 1 to 3.01 to 5.16 against a predicted 1 to 3 to 5. Their absolute magnitudes fall 6–9% short of the nominal mechanical prediction. The experiment supplies a ruler, an external clock and a measured mirror response. The atom's support recoil was not resolved.

## What the apparatus actually reads

I received the common protocol and the Steffen source lead. I selected the independently driven acceleration series because the static potential gradient in Fig. 2 was itself inferred from phase. See Steffen et al., [PNAS 109, 9770–9774 (2012)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3382480/), [Fig. 4b, p. 9773](https://arxiv.org/pdf/1404.3994#page=4) and [inertial-force methods](https://arxiv.org/pdf/1404.3994#page=5).

A cesium atom in a standing wave of wavelength 866 nm has two spin components shifted by half a lattice pitch each in opposite directions. Each opening step adds **one full pitch** $d=433$ nm to their *relative* separation. The other half of the n shifts closes the interferometer. At maximum separation $D=nd/2$, a piezo accelerates the lattice for $T=20$ μs. A Michelson measurement calibrates the mirror's voltage response. The interferometer readout is an offset-corrected spin fringe phase, extracted from down-state detections while the final microwave probe phase is scanned. The authors report about 5% atom loss indistinguishable from up-state outcomes. No independent loss-conditioned fringe likelihood is available here.

For positive lattice acceleration $A g_0$ the inertial force on the atom in the lattice frame is $-m A g_0$. At constant separation during the pulse the phase in cycles is

$$
\frac{\Phi}{2\pi}=-\frac{m g_0 T}{h}\frac{n d}{2}A .
$$

The sign follows the *decreasing* ordinate and theory lines in Fig. 4b. The text gives the positive magnitude for the applied force and a positive phase increment under its path convention. Reversing arm order conjugates the phase. There is no negative-A sweep here to determine an absolute orientation. Use $g_0=9.80665$ m/s² as the conventional g, exact SI h, the [cesium-133 mass](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ascii=ascii&ele=Cs) 132.9054519610 u and [atomic mass unit](https://physics.nist.gov/cgi-bin/cuu/Value?ukg=) $1.66053906892\times10^{-27}$ kg. The nominal impulse per unit A is $4.32855\times10^{-29}$ kg m/s. This is a force integral relative to the accelerated frame. It does not demonstrate a freely recoiling platform. A common laboratory velocity change and any work imparted to the lattice and its actuator must be included in a closed experiment.

## Signed extraction

For the 1224 × 1584 render of p. 4, read nonzero marker centers from the top left. Use x=179 and 597 for 0 and 5 g, and y=1012 and 1249 for 0 and −.6 cycles. The [script](force.py) lists all 24 visible nonzero centers. I omitted the overlapping zero-acceleration markers for all three series and did not sample the theoretical lines. The data have already had phase offsets removed. I fit a separate intercept to each series and use unweighted slopes because many error bars are obscured. The RMS columns use the same centered points, in cycles. In the last column the null is a co-located memory with identical force response for both internal states, no induced phase gradient and an arbitrary constant offset.

| Total shifts | Separation μm | Points | Predicted cycles/g | Fitted cycles/g | Fixed zero intercept | RMS mechanical | RMS null |
|---:|---:|---:|---:|---:|---:|---:|---:|
|4|.866|10|−.05657|−.05138|−.05097|.0175|.0710|
|12|2.598|6|−.16972|−.15473|−.16295|.0141|.1241|
|20|4.330|8|−.28286|−.26496|−.26381|.0191|.1437|

Taking the 4-shift slope as the only calibration would predict −.15415 and −.25691 cycles/g on the longer paths. Calibrating directly from the nominal impulse instead gives inferred separations of .787, 2.369 and 4.056 μm. All three are smaller than nominal. The first analysis cancels a common gain. It cannot establish the absolute pitch.

**Stability checks.** Independent ±1 pixel perturbations to every marker coordinate and axis endpoint produce conservative slope intervals of [−.05497,−.04797], [−.16608,−.14412] and [−.28927,−.24278]. For centered sums $S_{xy}$ the error is bounded by $\sum_i(|x_i-\bar x|+|y_i-\bar y|)+N$ since centering does not increase the noise vector's Euclidean norm. Bound $S_{xx}$ analogously, then include the two endpoint spans. This checks digitization only. Restricting to the same four nonzero accelerations near .47, .94, 1.41 and 1.88 g in all series changes slopes to −.07781, −.14568 and −.27623. The attractive full-range ratios are not robust precision equalities. The short range has much less leverage.

The authors anticipate actuator nonlinearities and mechanical resonances. The uncertainty in actual acceleration versus setting, residual spin shifts, path preparation, offset removal and joint raw fit errors is insufficiently known for a formal likelihood or discovery claim. The static-gradient precision quoted in their Fig. 2 does not apply to these slopes. A prospective normal design with .05 split among three families and three slopes and 90% power to detect a 10% deviation would require combined standard errors no larger than .00140, .00419 and .00698 cycles/g respectively. Include actuator calibration in those budgets.

## Does this require a spatial path?

The data strongly improve on the zero-response null in RMS. A more capable internal memory can store the step index j and apply a controlled phase $-2\pi j m A g_0 dT/h$ during the hold. With $j=n/2$ it reproduces every displayed slope without moving the atom. It must acquire the acceleration signal or an equivalent controller command, which is an extra coupling. A spin-state-dependent phase response could also matter. The crossed double-diamond control in Fig. 2 suppresses a static gradient by about a factor of ten, but it is not a blind reversal of the Fig. 4 actuator.

A sharper experiment would randomly address only one proposed location with a localized, spin-independent force pulse unknown to the controller. Require reversed pulse and arm signs, a vanishing common-path signal and a local counterforce reading on the pulse source. A delocalized mediator that also reaches the memory remains a rival. Independently bound the remote field or block the route. Monitor energy and impulse in the trap, kick source and outgoing radiation. Local addressability, a clock controlling the hold and an independent force calibration are still resources. Measuring position-induced phase does not establish that physical length arose from the register.

**No full-turn test.** The nominal impulse for one full turn at one pitch would require 35.35 g for this pulse and would have free-atom recoil energy $E_*/h=8.007$ kHz. The actual nonzero settings do not span a full turn even at their respective separations. The ideal returns for n=4,12,20 would be at 17.68, 5.89 and 3.54 g, beyond each series. The quoted 120 kHz local trap frequency is not an independently measured minimum band gap along a closed unit pump. This dataset cannot score that proposed gap lock.
