# LAW-0029 · Ordered Stark–Doppler imbalance and phase memory

## Falsifiable extension

The static comparison currently tests full versus truncated conventional Mathieu dynamics. This extension instead asks whether the material clock accumulates phase from a retained local record of the imbalance between Stark and kinetic shifts. The extension is phenomenological. Existing LAW-0029 results do not establish nonzero memory or fix its magnitude. A linear response in the trap, ion, laser or measurement chain can mimic this model, so those responses need independent controls before any phase contrast can be attributed to the clock.

At a registered local reference marker k, let d_k be the signed conventional phase increment in radians inferred from separately calibrated motion and RF records. Represent one retained material state z, in the same units, by

    z_k = r z_(k−1) + (1−r) d_k
    phase increment = (1−g) d_k + g z_k

with 0<r<1 and 0<g≤1. Use the updated state at the current marker. A stationary drive gives the standard phase increment after settling. The model imports the reference-marker stream and the conventional clock calibration. It makes a claim about phase accumulation at fixed marker histories and does not derive an interval or distance scale.

## Held order reversal

Prepare the clock at baseline with z=0. Use matched m-marker blocks with differential calibrated increments +D and −D about a common reference. Choose operating points on opposite sides of the measured cancellation, maintaining trap stability and comparable confinement. Randomize the streams +D then −D and −D then +D. For each stream use an independently timed Ramsey gate ending on the last marker. Normal operation will use recorded ramps and their uncertainty in the recurrence. The ideal rectangular formula is a design check.

The conventional instantaneous rule with a flat gate and equal integrated imbalance predicts zero order contrast. With the stated update, positive-first minus negative-first is

    ΔΦ(m) = 2 g D r (1−r^m)^2 / (1−r).

It is positive for D>0 and a gain of the registered sign. If the gate instead runs through a return to baseline, the signed residual phase accumulated after the final block is the opposite of the prompt contrast in the long-tail limit. At a finite baseline extension of L markers the measured order contrast becomes r^L ΔΦ(m). This decay and sign reversal constrain the prediction in addition to the prompt measurement. With r=0.8, two held lengths m=7 and m=32 differ by a factor of about 1.60 in prompt amplitude. The value r=0.8 is an illustration only.

## Calibration and failure rules before laboratory acquisition

Calibrate g and r on separate single-step holds and recovery traces at A, using an independently referenced clock phase reader. Keep both orderings and at least two block lengths held at a qualified confinement. Calibrate the Ramsey sensitivity function, sideband-derived motion including switching transients, RF feedthrough and pickup, laser/reference phase and servo bandwidth without using either held ordering. Phase injection through an independent actuator must recover its known trace. Run zero-imbalance/sham switching and reverse the sign of D with the same gate. Report the control residuals and retain all issued orders, failures and gate windows.

Freeze g, r, covariance, gate response and the conventional prediction using measured waveforms, including known atomic and instrumental response. Require disjoint 99% intervals for the calibrated memory forecast and conventional prediction, including bounded systematics, at both held lengths. The measured order contrasts and decay must agree with the same g and r. A null that excludes the registered nonzero forecast falsifies its transfer. A prompt signal with the wrong decay, sign or block-length dependence also falsifies it. If calibration admits g=0, or controls cannot exclude a chain-memory explanation, report unresolved. Use the resulting bound on g rather than interpreting null as support. No laboratory data or instrument feasibility are established by this checkpoint.
