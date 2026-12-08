# B58 independent checks on source, clocks and detector selection

Two finite balances and stationary clock comparisons can leave unresolved structure between stations. With the exact positive-energy example below, the crossing rod and radar change by only 0.00004253 and 0.00016762 in their respective geometric units. The simulations distinguish certain source families once the source law, instrument calibration and spatial layout are specified. Their successful held transfers do not uniquely determine a continuous source profile.

## Where the release stops

In a static Schwarzschild annulus write $f(m,r)=1-2m/r$. Its coordinate-time lapse is $C\sqrt{f(m,r)}$. Continuity of proper clock rate across a stationary boundary fixes the ratio of the two lapse normalizations at that radius. The original single shelf at 1.60 separates inner mass 0.125 and outer mass 0.135. Take two new shelves at 1.51 and 1.78. Matching the square of the original inner lapse multiplier gives

$$
 \frac{f(x,1.51)}{f(0.125,1.51)}
 \frac{f(0.135,1.78)}{f(x,1.78)}
 =\frac{f(0.135,1.60)}{f(0.125,1.60)}=\frac{133}{135}.
$$

The left side decreases strictly with $x$ between the two masses. Its unique solution $x=10579/80600$ makes both new mass jumps positive. The annular masses outside this gap, the inner lapse normalization and the outer time convention are identical. Consequently every stationary redshift comparison with clocks wholly outside the gap agrees, as do the supported force readings at the two specified stations. The models have different proper shell rest masses, binding energies and internal curvature. This is a stationary degeneracy with fixed ADM mass differences. It imposes no matching of the transient shell stresses, assembly work or propagation times.

| Measurement | Difference, split minus single | Absolute symmetric error where predictions can overlap |
| --- | ---: | ---: |
| Interior/exterior stationary clock ratio | 0 | 0 |
| Crossing proper rod | −0.0000425255 | 0.0000212627 |
| Round-trip proper time on clock at 1.18 | −0.000167623 | 0.0000838114 |
| Angular sectional curvature at 1.55 | +0.00335838 | 0.00167919 |

The rod integrates $dr/\sqrt f$. The radar integrates $2N_{home}dr/(Cf)$ with the receiving clock's proper normalization. The integral distances use fixed areal endpoints 1.18 and 1.96. A rational calculation and an independent numerical quadrature verify the predicted separation. [Predictions](shelf-predictions.csv) · [Exact rational check](shelf-check.csv).

## When the release occurs

Use a unit-duration short clock and two increasing differential-rate profiles $H(t)=t$ and $H(t)=t+0.8\sin(16\pi t)/(16\pi)$. Their minimum derivatives are 1 and 0.2. They coincide at all nine boundaries of eight equal cells and have exactly the same area in each cell. Their quarter-cell instantaneous rates differ by $0.8/(16\pi)$. At every cell midpoint their cumulative readings differ by $1.6/(16\pi)^2 = 0.0006332574$. Calibration to G227's short differential clock gives a monotone physical mass-release history for each candidate. The normalized rate $H$ is realized by inverting the apparatus's differential lapse, conditional on its spherical source law and known areal stations.

An affine instrumental drift and a ±2% relative response gain are fitted across the original and added samples together. The smallest possible maximum residual is 0.000316629 normalized units. At the independently fitted conversion of 0.179995 rad per normalized unit, that residual is 0.00005699 rad. Even the full unadjusted midpoint gap, 0.00011398 rad, lies below the registered short phase reading's ±0.00012 rad. Eight boundary reads and this nominal precision cannot guarantee a unique waveform. The numerical example was fixed before held observations. [Gate predictions](gate-predictions.csv) · [Nuisance fits](nuisance-predictions.csv) · [Short conversion](meter-check.csv).

## Independent comparisons with the four batches

| Instrument | Independent result |
| --- | --- |
| B55 gravity and two clocks | The raw support forces and rods give a work coupling of 0.005719895 and shelf fraction 0.500277, bounded between 0.496635 and 0.503914 under the stated absolute errors. Sixteen rod/radar comparisons across the two layouts and two timing worlds pass 0.00025. Their maximum error is 0.00002191. The G226 outer observer's radar differs from an inner observer's radar. Both forecasts were saved before the held data. In T163 both clocks averaged from captured proper times agree within 1.2×10⁻¹¹ with the reported conditional means. All 12 detector budgets close including repeated misses and sense/trigger/reset costs. |
| B56 recurrent flux | From the funded short signed contrasts the cyclic phase is 0.680031 rad. All 60,778 terminal rows across 48 configurations conserve field plus bank plus latch energy and meet modular Gauss balance. In each configuration the sum of incident home visits equals registered captures plus missed visits. Repeated visits enter that sum. Each home latch consumes one gap. The 48 configurations reuse graphs and source preparations. |
| B57 physical arrivals | A two-state reconstruction uses total excited-site count two in a six-site bath, then recomputes all eight ordinal outcomes from the actual grant records and original seed weights. All 24 configuration tables close to unit launch mass. Live slate yields 0.102095 home registrations and 4.218361 missed visits per original launch. Released spring work is 3.670131, split into 2.752599 retained and 0.917533 dissipated. The check also tests first allowed piston completion, pressure versus FIFO selection, and elastic momentum on every grant. |
| B58 material instruments | Direct matrix exponentiation in the two laboratory coordinates reproduces signed actions −0.708737 and −0.727187, mechanical work 1.878761 and 0.446178, and the finite support responses to within 4×10⁻¹³. Shared signed heat in the two finite absorbers has opposite signs. The independent heat variance includes both directions of one-quantum exchange and sums over the input density matrix. |
| G227/G231 atom bridge | Rebuilding the stopped launch population from G231 grant records, then applying the explicitly supplied weak gravitational transfer and laser sampling, agrees across all six fixtures to 5.1×10⁻¹³. On live slate the mean unwrapped phase is 2.438272 rad, the ensemble fringe angle is 2.515195 rad, and visibility is 0.667007. Substituting the unit phasor of the mean produces complex error 0.338865. The flux release-to-gravity conversion, propagation delay, length unit, laser response and positive differential acceleration are inputs. |

[Rod/radar](geometry-checks.csv) · [Gate and detector work](detector-checks.csv) · [Charge and visits](flux-checks.csv) · [Causal arrivals](arrival-checks.csv) · [Support](support-checks.csv) · [Heat](heat-checks.csv) · [Atom transfer](bridge-checks.csv).

### Eight action-ratio intervals

T171 tests two fixtures, two material worlds, and fine/coarse readouts. Its eight pointwise 95% Fieller intervals all cover the input ratio, while seven exclude the other candidate. As a retrospective familywise sensitivity, use per-interval two-sided coverage $1-0.05/8$. The union bound permits dependence from the shared reference. All eight intervals still cover their input. Four of four fine and one of four coarse intervals exclude the other candidate. The heavy shifted coarse interval's pointwise lower limit of 1.00000337 moves to 0.957284 after correction. Coverage is nominal under the calibration's Gaussian approximation and the supplied noise law. Eight is the number of possible interval coverage failures for this family. The 16 two-clock candidate goodness-of-fit tests and 20-experiment numerical scores answer different questions. [All interval endpoints](interval-checks.csv).

### Scope and replay

The prospective supplement predictions and calibrations precede held output checks in this supplement’s [Git history](history.bundle). Git records establish file ancestry and identity. They do not independently establish wall-clock time or human blinding. Forty archived tables cover pre-held predictions, short precision bands and auxiliary uncertainty, reset and source-profile forecasts. The numerical scores independently recomputed here comprise 4,056 primary comparison rows in B55/B56/B58 and 1,800 eligible receipt-level plus 300 pooled clock comparisons in B57. Several measurements use the same launches, calibration and fitted nuisance parameters. The counts describe comparisons on these particular fixtures. Individual failed forecasts remain in the primary reports. [Comparison counts](comparison-counts.csv) · [Archived forecast hashes](forecast-histories.csv).

From this directory in the complete repository run `bash replay.sh` with Python 3.11 or later, NumPy, SciPy and Git. The replay regenerates all supplement tables, reconstructs the numerical forecast-before-held history of all twenty archives, and checks every listed table against the published byte sequence. The G231 bridge check also reads the sibling B58 clock-transfer supplement. This is a synthetic validation apart from primary G235's explicitly retrospective comparison with a published neutron measurement.
