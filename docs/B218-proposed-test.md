# Next acquisition and two follow-ups

These are prospective laboratory or astronomical measurements. They contribute zero to the 100 completed tests. The numerical echo design audit checks the consequences of the stated contact law. It contains no new physical data.

## Same-probe double contact with a controlled intermediate record

Preserve the same spin-½ probe, polarized J=1 source, reference arm and path phase through two π-sector contacts. Unlike T521, no fresh probe enters for contact two. Randomize the intermediate pointer coupling after preparation. Independently calibrate the relative scattering phase using a preparation populating both angular-momentum sectors, a path reference, and quadrature measurements. Characterize cross-talk, lost returns, probe purity, switch probabilities and angular spread before unblinding. Monitor the marker's relative *complex* overlap with a coherent reference. Separate tomography of the two pointer states leaves their relative phase undetermined. An inert, mechanically equivalent coupling and an aligned source provide controls.

| Calibrated real pointer overlap | Coherent negative port | Coherent final recoil | Fixed irreversible record, port / recoil |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 0.0650874 / 0.0144639 |
| 0.4 | 0.0390524 | 0.00867832 | 0.0650874 / 0.0144639 |
| 0 | 0.0650874 | 0.0144639 | 0.0650874 / 0.0144639 |

Record the joint port/recoil/missing table per issued trial. Require combined one-standard-error uncertainty at most 0.003 per marginal, including the independently calibrated nuisance covariance. Use a joint 99% predictive region for the complete held-out settings. Reject a model if its observation vector falls outside that region after accounting for detector calibration and mismatch of the two contacts. If the required phase, overlap or uncertainty cannot be resolved, report the test as inconclusive. A counting process with unconstrained setting-dependent transition rules can mimic either result. [Derivation, independent matrix check and limits](../supplements/B217-coherent-echo/README.md) · [Calibration addendum](../supplements/B217-coherent-echo/calibration-addendum.md)

## Decay clock stopped after a field-sign switch

In stopped positive muons, measure the positron energy and hemisphere with a calibrated sign switch at 0.9 mean lifetimes. Use the registered 1–2.8-lifetime gate and record issued, missed, accidental and selected counts. The signed yield per issue is +0.027070 for the switched phase and −0.029840 if the instrument ignores the switch. Freeze the energy response, polarization, gate offsets, field timing and uncertainty using controls. With standard error below 0.003, a repeatable absolute discrepancy above 0.010 rejects the transferred ideal response. The lifetime and driven field remain input standards. [Simulated apparatus](../experiments/T546/protocol.md)

## A flare illuminating two sides of a maser ring

Preselect two spots in a common ring with signed geometry fixed independently of the flare timing. A hypothetical radius of 0.150 ± 0.003 pc, inclination 84.0° ± 0.3° and conjugate azimuths 60.0° ± 0.5° and 120.0° yield a signed far-minus-near delay of **177.71 days** for prompt re-emission. A near-side-only model predicts zero for the difference at these matched slit coordinates and velocities. Use the same central flare so its timestamp cancels. Independently constrain differential excitation lag and keep its uncertainty within the budget of 2 days per spot. For independent surveyed radius, inclination, common azimuth parameter and timing errors under those assumptions, the combined standard uncertainty is 5.28 days. An absolute residual exceeding 15.84 days challenges the prompt-geometry prediction. An unmatched flare or unbounded excitation lag is inconclusive. No matching observed source is assumed. [Simulated delay and position degeneracy](../experiments/T567/result.md)
