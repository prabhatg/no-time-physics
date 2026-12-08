# T127 · Two clock materials record contact impulses

The rotor, two-level probe and their joint reading all passed 0.01 on both held words when the forecast used the correct material family. The largest complex error was 0.000962 for the symmetric material and 0.000950 for the skewed material. Using the other equally well calibrated family failed five of six readings in each direction. The fresh-contact rival failed six of six in each material.

The strongest ambiguity is the rotor on the return word. Its two population phasors differ by 0.062765. Both source families have the same complete ordered two-contact probabilities, P(00,01,10,11)=(0.34,0.16,0.16,0.34). Any common forecast based on those data must miss one of these rotor readings by at least 0.031383. This triangle-inequality bound from the held results exceeds the target even with infinitely many pair-calibration launches. The doublet on the return word also has a floor of 0.019566. The other four phasors were measured but their half-separations fall below 0.01.

The binary contact word has no coordinate-time inputs. Clock A counts absolute material impulse on a finite rotor. Clock B follows ordered rotations induced by those same impulses. The measurements compare two kinds of material memory of encountered momentum transfer. Neither clock advances in a completely quiet interval in this model. Whether two clocks that do advance freely share a physical interval remains unanswered. The asymmetric and symmetric sources predict triple-reflection probabilities of 0.2375 and 0.2600, respectively, in a new local three-contact calibration.

![Maximum held forecast error by material and model](figure.svg)

## Calibration and checks

All five B41 instruments used one recorded calibration of 262,144 two-contact preparations. The fitted per-contact reflection fraction was 0.499615 ± 0.000814 and the two-reflection fraction was 0.339111 ± 0.001007. Uncertainties here are standard errors across the 64 independent census blocks. The inferred covariance of the two reflection indicators was 0.089496. The symmetric and skewed models use the same measured moments. The independent-draw rival fits only the single-contact fraction.

Each main score compares the numerical forecast frozen before held scoring with a population expectation over the specified contact words. The largest difference between the two exact record-weight algorithms was 5.55e-17. Six additional simulation blocks contributed 24,576 independently drawn trajectories per held preparation. Their largest deviation from an exactly integrated unconditional channel was 0.003709; the channel-specific standard errors appear in the trajectory check. The scalar reference updates the two-level state as a spinor, independently of the Bloch-vector method, and tracks both finite stores and all six momenta. Its checks are executed on every archived weighted record.

[Scored readings](observations.csv) · [Population records](records.csv.gz) · [Independent trajectory comparison](trajectory-check.csv) · [Frozen protocol and assumptions](protocol.md) · [Replay](README.md)
