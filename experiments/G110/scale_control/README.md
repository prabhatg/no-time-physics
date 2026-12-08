# When does agreement of a bound clock fix the interaction scale?

Under a restricted deformation, one independently measured bound-state beat fixes something that the radar and decay records leave open. Assume the same hopping exposure Jτ/ℏ, a separately calibrated bare label offset, and an **unwrapped** binding phase. If all contact attractions change by a common positive factor relative to hopping, preserving the A/B binding phase forces that factor to equal one. If the two attractions can change independently, even the full signed beat has an ambiguity.

For the infinite attractive chain at zero center-of-mass momentum, let a and b denote the original positive attraction magnitudes divided by J, with b>a. The difference in binding magnitudes divided by J is
```text
D(x) = sqrt(16 + b²x²) − sqrt(16 + a²x²).
```
Here x is the common multiplier. For x>0 the derivative is positive. Squaring the two positive terms in D′(x)/x reduces the comparison to the sign of (b²−a²)[16(b²+a²)+a²b²x²], which is positive. The Z3 certificate verifies the factorization and its sign for real squared strengths. Thus an unwrapped binding phase at known Jτ/ℏ fixes x in this one-parameter family. Finite ring effects, a varying bare offset, or an unknown phase winding require additional information.

For a wider family choose the A strength freely and solve for B using the measured D. Independent diagonalization on a 96-site ring gave the same normalized gap **1.0772824537** for the two matched specimens. Their A contact probabilities were **0.5034946654** and **0.6967195175**. This is a bound-clock sensitivity calculation added after G110's primary 32-site three-instrument run. It uses the original contact and hopping calibrations. A structural assumption about how interactions change is needed before agreement of one kind of clock can fix all material couplings.

Run `bash replay.sh` with Python, NumPy and Z3 (CLI or shared library). [Specification](protocol.md) · [Direct numerical results](readout.csv) · [Exact derivative-order certificate](order.smt2)
