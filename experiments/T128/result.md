# T128 · Local readout on two orderings of a collision network

Moving disjoint contacts across one another and across the readout preserved all three population quadratures to the displayed precision. The original rotor reading was (0.367307, 0.610948), the doublet (0.635427, 0.543088), and their exchange (0.890534, −0.286529). Changing the order of contacts that share a particle displaced these complex readings by 0.062528, 0.034204 and 0.026983. All three changes exceed 0.01.

The calibrated local rule passed nine of nine held readings, with maximum complex error 0.000857. The competitor that assigns a clock kick to every remote spectator contact failed nine of nine. The fresh-contact model failed seven of nine. Pure reordering was tested on an explicit contact circuit, including a local readout; equal readings follow from disjoint state updates commuting conditional on the shared scattering type. The changed-order control shows that material encounters sharing a degree of freedom can be distinguished.

This is an ordering result for one supplied local update law. It does not recover spacetime dimension, propagation speed, autonomous free ticking or Lorentz symmetry. The local coordinate-free treatment assumes the causal ordering of each particle’s encounters and each clock’s recoil response.

![Maximum held forecast error by material and model](figure.svg)

## Calibration and checks

All five B41 instruments used one recorded calibration of 262,144 two-contact preparations. The fitted per-contact reflection fraction was 0.499615 ± 0.000814 and the two-reflection fraction was 0.339111 ± 0.001007. Uncertainties here are standard errors across the 64 independent census blocks. The inferred covariance of the two reflection indicators was 0.089496. The symmetric and skewed models use the same measured moments. The independent-draw rival fits only the single-contact fraction.

Each main score compares the numerical forecast frozen before held scoring with a population expectation over the specified contact words. The largest difference between the two exact record-weight algorithms was 2.78e-17. Six additional simulation blocks contributed 24,576 independently drawn trajectories per held preparation. Their largest deviation from an exactly integrated unconditional channel was 0.005215; the channel-specific standard errors appear in the trajectory check. The scalar reference updates the two-level state as a spinor, independently of the Bloch-vector method, and tracks both finite stores and all six momenta. Its checks are executed on every archived weighted record.

[Scored readings](observations.csv) · [Population records](records.csv.gz) · [Independent trajectory comparison](trajectory-check.csv) · [Frozen protocol and assumptions](protocol.md) · [Replay](README.md)
