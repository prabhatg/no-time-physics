# G172 · A local inverse cannot recover coherence held by a separate copy

With a π marked-branch phase and an initially blank pointer, reversing the marker restored the path's X reading to 1 when the outside copy was idle. If an orthogonal copy record had escaped, the same local reversal produced X = 0 to roundoff. Undoing the copy first restored both X = 1 and the initial pointer excitation.

The fresh path state |+⟩, original finite pointer and a single blank external bit undergo three explicit operations. A controlled pointer rotation marks the path. A second rotation, conditional on the pointer, writes an adjustable copy. Finally the first marking operation runs in reverse on its original path and pointer. The readout averages over the external bit. A fully escaped copy caused a residual pointer excitation of 0.42 at the cold held setting. Exactly half the outside bits were excited. At the zero-phase setting, with identical calibrated marker probabilities, an escaped orthogonal copy left X = 0.84. Which information reaches the outside register therefore matters for an inference based on local reversal.

A calculation propagating individual conditional environment amplitudes reproduced the joint three-qubit density matrix. Reversing both interacting registers restored every tested initial memory state, including the βΔ = 2 thermal control. All-launch bright probabilities retain the original B31 home gate of 0.00292114. No successful revival is inferred for the other launches. G171's signed port estimator and this physical recovery of the original state are distinct measurements.

The model assumes control of the local inverse pulse, a separately addressable outside memory for the full-reversal control and no further unobserved environment. An observed echo tests that class of coherent-storage models. It cannot by itself establish the microscopic origin of time or exclude every classical model for single-qubit fringe data. [Quantum eraser comparison](https://doi.org/10.1103/PhysRevA.25.2208)

[Frozen protocol](protocol.md) · [Raw B31 transfer](transfer.csv) · [Numerical readings](observations.csv) · [Figure](figure.svg) · [Replay](README.md)
