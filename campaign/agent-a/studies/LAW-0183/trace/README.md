# Longer trace challenge on the original film

A fresh determinant-weighted W=2, L=6, T=24 test of the two fixed LAW-0182-joint continuations finds large **early** discrepancies. The axial midpoint precision is about 92 times worse than the A–B separation. There is no evidence here for a particular limiting speed.

## Frozen comparison

Use m_sq=.10652 and Wilson m=.1. The original operator pair is U=sin Δθ and V=sin(2Δθ)/2, with momentum projection and signed first stars as in LAW-0182. AA in the logs denotes UU, AB denotes UV, BB denotes VV, res denotes V−.82U. For a fitted atom of energy E, direction v and T=12 weight w, fix R=w tanh(6E) and predict

    C24(t) = Σ R vvᵀ cosh((12−t)E)/sinh(12E).

A is the threshold-locked mixture and B has the higher threshold near the free lattice value. Table errors take the larger of two delete-block jackknife estimates. The last column is a later check requested in Agent B's review.

| Star and Euclidean lag | UU measured | A | B | Free, T12 anchor |
|---|---:|---:|---:|---:|
| Axial 0 | .153158 ± .002334 | .172217 | .174779 | .163919 |
| Axial 1 | .058182 ± .001961 | .073652 | .058885 | .062611 |
| Axial 2 | .022412 ± .001826 | .033804 | .020823 | .023915 |
| Axial 12 | −.001046 ± .002457 | .00002928 | .00000251 | .00000316 |
| Diagonal 0 | .198887 ± .002043 | .212881 | .212881 | .202895 |
| Diagonal 1 | .054030 ± .001725 | .050351 | .057501 | .054366 |

At t=0 the fixed forecasts miss by 8.17 and 9.26 errors axially, 6.85 each diagonally. The original fitted amplitudes were already displaced from the T12 means. Freezing those amplitudes is a strong assumption. Even the diagonal res-res midpoint produces a marginal discrepancy of 3.28 errors for both models. Many correlated tests and only eight large blocks make borderline discrepancies fragile. No family-wide significance is assigned.

For mobile charge take both wall dressings, average by field, and keep the three T12 mixtures from LAW-0182-joint/audit/witness.py. For each atom x=exp(−E) of lag-one weight g, continue with amplitude g(1+x^12)/(x+x^11) multiplying (x^t+x^(24−t))/(1+x^24). This imposes a fixed fermionic thermal normalization. Rest and axial midpoints miss by 3.49 and 4.85 errors. The diagonal misses at t=1 by 3.17. Wall differences stay below 2.21 errors. Varying the trace length can change the thermal state and transition weights. The failures concern these particular fixed continuations.

## Sensitivity checks after the frozen test

* Z3 tests rounded forecasts and three-error marginal boxes enlarged by 10⁻⁸ for both forecast and box edges. Even allowing an arbitrary multiplicative constant per star, A cannot fit UU. Axially t=0 requires scale ≥.84866 and t=2 requires ≤.82503. Diagonally t=1 requires ≥.97027 and t=0 requires ≤.96306. B can fit UU, UV, VV and U-res across both stars at one shared scale. Adding res-res breaks feasibility. A free one-pole UU shape also works with a shared scale. These tests allow normalization changes only. A richer positive spectrum with the same thresholds remains possible.
* The free reference uses E=2 asinh(√d/2) for d=1,2 and T12 UU anchors .163922 ± .005244 and .202895 ± .003790. Treating the anchor as exact gives a marginal failure at axial t=0. Propagating its independent statistical error in quadrature leaves every deviation below 1.88 errors. The same residue hypothesis also predicts C12(t)=C24(t)+C24(12−t) by folding each periodic kernel. For 0≤t≤6 the difference stays within 1.80 errors, with the T24 covariance retained. Fold.lean checks the integer polynomial identity after clearing denominators.
* The **real-time** t=1 axial impulse forecast 2ΣR v₁² sin(E) is .213080, .302777 or .269017 for A, B or free. The smallest separation is .033760, so equal absolute error budgets must each be below .016880 for disjoint bands. The free anchor alone contributes about .00861 at one standard error. Diagonally the three forecasts are .411819, .409028 and .392786, demanding below .001395 per band. No delayed real-time response was measured. Euclidean lag one is a different observable.

## Audit and replay

Run `bash replay.sh` here with the parent dependencies, GNU C++17 and Lean. The sampler and Wilson reference are copied from LAW-0182. poles.log is LAW-0182-joint/matrix.log. The anchor excerpt can be reconstructed with `bash anchor.sh PATH_TO_DECODED_t182 |cmp - anchors.dat`. The protocol and original code hashes are in freeze.sha256. The free reference, folding and scale checks were added after scoring.

Two starts, 10,000 warmup sweeps each, then 128 fields per start every 12 sweeps. Weight ESS 255.76/256 measures determinant overlap only. Max weight .00432. Plaquettes .95596 and .95563. Lag-one axial UU correlations .20 and .39. Cold and hot axial UU means .14972 and .15661, a visible start dependence. No defects or resolved winding on saved fields. The hot run recorded one accepted flux move including warmup. Sector weights and unrestricted equilibrium remain unverified. All results are conditional on sampled histories.

At W=2 there is no normal Wilson hop. The three remaining gamma matrices split into opposite Pauli triples, giving D and D†. The determinant is |det D|². A checkerboard Schur complement and its full inverse supply both spin traces. renew.py checks against the original four-spin solves on random small fields and compares UU with the original gauge routine on every saved field.

Replay regenerates raw streams and the 256×153 rows under a temporary directory, verifies SHA-256 and compares full tables. To retain rows set BLAS and OpenMP thread counts to one and run `bash streams.sh DIR && bash fields.sh DIR` with a fresh directory. Columns are start, sample, log determinant, two stars × 13 lags × (UU,UV,VV), then two dressings × three stars × 12 lags. score.log uses G followed by star (0 axial, 1 diagonal) and model (0 A, 1 B), and C0,C1,C2 for rest, axial and diagonal charge. null.log and boxes.log contain the sensitivity checks. Durations here use supplied Euclidean slices and distances use supplied lattice steps. Neither emergence claim follows. Manuscript remains on hold.
