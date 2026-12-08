# T12 · Matching one probe on the finite receiver

Probe A gave +0.200000 on two routes selected directly in the finite receiver. Separate rest calibrations predicted **B = +0.297465 on both**. At the same 32-site receiver and external gate, B instead gave **+0.443053 and +0.471681**. The B gap of 0.028628 exceeded the frozen threshold of 0.020. Both forecast errors independently exceeded 0.010.

| Route, upper / lower arm | Upper entrance hopping v | Detection probability | A phase | A population | B predicted | B phase | B phase minus prediction |
|---|---:|---:|---:|---:|---:|---:|---:|
| R1, A.B / AB. | 1.954498 | 0.363717 | +0.200000 | 0.306025 | +0.297465 | +0.443053 | +0.145588 |
| R2, A.B / .BA | 1.126584 | 0.771347 | +0.200000 | 0.371342 | +0.297465 | +0.471681 | +0.174216 |

The table shows dimensionless signed phase readings conditional on detecting the carrier in the chain. Detection probability refers to all launches. A dot is a site with no probe exchange. Each upper and lower arm contains one A site and one B site. Both selected geometries are distinct from T07's original pair. The complete data also include the second signed quadrature, B population and unnormalized matrices. [Route readings](readings.csv) · [Detection matrices](density.csv) · [Figure](T12.svg)

## How the prediction was made

A rest pulse coupled the source to A alone or to B alone. Each material's response at duration 1/4 fixed its exchange rate on the initial rising branch. Fresh pulses at durations 0 and 1/2 checked that fit. The rates were 2/3 and 1 in units of J/ℏ. The scalar reader interprets Q_A as sin(2g_A u). At Q_A=1/5 it infers u=0.151018 ℏ/J and predicts Q_B=sin(2g_B u)=0.297465. This u is an interval inferred under the candidate law. The external evaluator independently chose the same actual gate, t=16 ℏ/J, for both routes.

At that gate, with the receiver and its coupling fixed, the selector read only Q_A and chain occupancy while varying v. The first two eligible arm families each bracketed Q_A=1/5. No route-B measurement was used to choose the geometries, v, or the common B forecast. The protocol was recorded in local revision df83f67 and both routes and their forecast in local revision 78f4b5ef7079fc9297b277687041682632828bd4 before running the separate scorer. The [A-only search table](selection_A_only.csv), [route lock](locked.csv), [lock checksum](lock.sha256) and [protocol](T12_protocol.md) preserve the selection independently of Git history. [Rest calibration](calibration.csv) · [Primary checks](primary.csv)

## What the match establishes

T08 had transferred the original absorbing-port routes unchanged and lost the A match. T12 searches for a new match on the finite receiver itself. It finds that the rest-calibrated A-only prediction still fails there. The route changes how the carrier samples the exchanges and re-enters the chain. Acceptance differs by over 0.40 and conditional A population differs by 0.065317. A reader with either additional observable could distinguish these routes. The result tests the one-scalar rule and the specified gate. The numerical A residuals on the locked settings are 4.76e−13 or smaller.

An independent rational-arithmetic certificate establishes a setting with **Q_A exactly 1/5** inside each original fine bracket. It encloses the possible B readings there in [0.443053466948, 0.443053467319] and [0.471681060292, 0.471681060470], respectively (bounds rounded outward here). The B separation is at least 0.028627592974 at the exact A match. Consequently every single-valued B(Q_A) incurs absolute error of at least 0.014313796487 on one of those two settings, even if allowed to choose a forecast other than the separately calibrated value. This is an exact statement for the specified finite-dimensional Hamiltonian, receiver observable and gate. [Certificate derivation and replay](certificate/README.md) · [Rational enclosures](certificate/bounds.csv)

At the stored settings, even the same source–A analyzer yields more information if it resolves three outcomes. Its positive, negative and zero probabilities were (0.456875, 0.256875, 0.286250) on R1 and (0.503839, 0.303839, 0.192322) on R2. Subtracting the negative probability from the positive one gives 0.2 in both cases. The zero outcome is the excitation outside the S–A analyzer subspace. Resolving that third outcome is an additional measurement assumption. An independent Chebyshev propagation using a different basis ordering reproduced all 142 A-only search evaluations and the complete matrices at the locks. [Analyzer distributions](audit/analyzer_probabilities.csv) · [Independent checks](audit/audit_checks.csv) · [Audit source](audit/analyzer_audit.py)

The model supplies a spatial graph and boundary, the initial excitation, contact strengths, analyzer sign, a unitary Schrödinger law and time in both pulse calibration and the receiver gate. This simulation therefore supplies a failure criterion for a proposed emergent interval. It does not establish that time emerges, nor that these observables exhaust the route information available to every apparatus.

Dense spectral propagation and an independently assembled sparse exponential agreed within 3.59e−14 per full-state amplitude and 3.77e−15 per unnormalized receiver-matrix entry. The blank positive control reached the chain on 25.8352% of launches with both conditional probe readings below 2.22e−16 in magnitude. Detaching the receiver gave zero collection. All 24 control checks and six primary checks passed. [Controls](checks.csv) · [Replay](README.md)
