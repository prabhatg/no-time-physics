# LAW-0242 · Can the volume field write its own record?

[Parent](../LAW-0241/README.md) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/522) · [Eleven sectors](joint.md) · [Challenges](audit.md) · [Next](next.md)

**A scalar excitation can generate a phase-blind record through a body's binding stress.** The same coupling sets a bound on the rate and constrains how the body moves in a radar experiment. A passive detector with the illustrative 5000 m/s stiffness budget, a 20 meV scalar and a specified flat local halo band gives at most **.00508 primary events per kg year**. The continuum fundamental would require a .517 nm rod. This is an idealized budget, with no demonstrated material implementation.

## Main results

1. [Conserved trace and absorption](spectrum.md). The integrated line strengths sum to the instantaneous dilation stiffness. Their inverse-frequency-squared moment gives the mass moment. Narrow resonances raise peak response but cannot beat the passive area bound for a fixed broad spectrum.
2. [Phase and backreaction](phase.md). Energy counting gives zero common-phase information. With a perfect independent comparison phase the ideal kg benchmark gives at most 6.65×10⁻¹⁷ Fisher information in one .207 μs window. [One shared sign](reuse.md) defeats the proposed reference-exhaustion explanation. Power, instrument cost and readout remain limiting.
3. [Clock and radar transfer](transfer.md). Measured line weights and static compliance give a sharp interval for mechanical response. A uniform axial stiffness collapses that interval. The passive material changes LAW-0241's ideal −5/16 ratio. Calibrated timing and length recovery survive only conditionally.

![Two sharply different radar responses allowed by the same absorption and compliance](figure.svg)

| Further test | Outcome |
|---|---|
| [Ordinary matter diamonds](support/diamond.md) | Two chain statistics constrain local curvature. Ideal Einstein dust gives −5/8 for the mean radar-to-count ratio. |
| [Thermal release](dark/README.md) | Five fixed thresholds miss the cold target at 20 meV. Refitting mass remains sensitive to plasma history. |
| [Nuclear and charge](nuclear/trace.md) | Binding gravitates with the whole mass. Composition contrast vanishes for the universal coupling. [Transmission](nuclear/README.md) breaks two previous rivals. |
| [Horizon pressure](horizon/README.md) | An apparent-horizon first law leaves Λ free. A literal pressure matches one expansion datum but fails the distance shape. |
| [Gravity](tree/README.md) | An adverse whole-domain trial at angular degree 2000 still needs a physical spectral crossing proof. |

This study tests the existing [metric action](../LAW-0239/action.md). It supplies no unique fundamental scale, new empirical detection or proof of spacetime emergence.

## Replay

Linux, Python 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 and built Mathlib v4.19.0. Set MATHLIB_ROOT to that checkout. Run `bash replay.sh` in this directory. Run `bash replay.sh --skip-lean` to verify stored Lean hashes and replay only the computational checks. All computation inputs are in the [manifest](MANIFEST.sha256). Historical links resolve inside the project checkout. See [review and tolerances](audit.md).
