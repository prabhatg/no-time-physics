# Can a faster material bond keep pace with light during a 0.8c reversal?

At radius 216, 12 of 12 previously unseen media kept the 512-channel bond clock within 1% of the independent light clock in every sliding window of 32 light returns. At radius 144, 11 of 12 did. The same 11 media passed on both routes. The original photon budget was used in these runs. On individual native bond exchanges the criterion was met throughout in 0/12 and 0/12, respectively. The resolution of the comparison matters.

With four times the binding photons, the same mechanical law passed every 32-return interval on 12/12 gentle turns and 12/12 tighter turns. At twice the field resolution those counts were 12/12 and 12/12. With the original photon budget the finer-grid counts were 12/12 and 9/12. The calibrated 32-echo window spans about 1.18 full material-clock cycles.

## The local change

Each binding exchange transmits two kinds of photons and a pilot from the driven inner site to the mobile outer site. Let η be rapidity along the one allowed spatial axis. For this hardware the local reception changes the outer site's rapidity by

**Δη(out) = 0.72 × (detected repulsion − detected attraction) + 0.85 × (sender rapidity − old outer rapidity) + Δη(sender since its previous launch).**

Photon counts in the first term use the fixed source normalization. The second term is the rapidity difference inferred from the received pilot's Doppler shift. The new final term is the signed sum of drive-induced rapidity changes registered locally at the sender between successive emissions. The sender attaches this one number to the pilot. The outer site acts only when the pilot arrives. The first tag is zero. The original mechanical coefficients were 0.18 and 0.45 with no impulse tag. The readout still evolves through its original two-level quantum exchange and uses the original population thresholds. No light-clock output or requested tick ratio reaches the mechanical or quantum gates.

The 512 channels act on **one outer mass**. They are independent material modes, each with its own incident quanta, number-conserving routers, and finite photon detection. Their received impulses are summed locally before a single recoil. The original case sends 98,304 repulsive and 32,768 attractive photons per flight. At 512 channels that is 192 and 64 photons per channel. The original occupied medium remains channel zero. New channels add independent carrier reservoirs, including fluctuations in their routes. This is a substantial material resource. Splitting a beam among repeatedly sampled copies of the same occupied paths would retain the common fluctuation. With coincident paths and identical survival probability, the sum of the independent finite-photon detection counts has exactly the original binomial distribution.

In the bright control each flight uses four times as many binding photons and one quarter of the recoil per detected photon. The static force balance and the two-level clock gates stay fixed. The outer site in free preparation receives no drive tag. In a separate rest test both sites received opposing rapidity kicks of magnitude 0.045. Recovery was the first of five consecutive readings within 5% of the predicted free gap, ln(3)/1.5. On each material's held-out seeds the median recovery was 7 exchanges for the original bond and 3 for the final design. The single-channel pilot with quarter recoil took 32 exchanges. Sending information about the drive and restoring a deformed free bond are distinct operations.

## Comparison with the light clock

We reused the field simulation's actual inner-marker trajectories, detector events and independent mirror reflections. The reference pulse bounces between two contours of a driven material wall. The two primary turns have station radii 216 and 144. Radius 144 has the larger peak acceleration. The trip coasts at 0.8c in both directions. The turn is bounded by the same physical gate on its outgoing and incoming crossings. Home calibration for each design uses 1,700 consecutive light returns in stationary trials, averaged over seeds 0–7. The calibrated conversion is frozen before validation, with one common value across seeds, profiles and lattice grids. The full-trip reunion-ratio diagnostic independently uses the actual home reading on that trip.

Starting at every eligible light return, we compared the bond's phase advance with its stationary expectation over the next 32 light returns. We included both edge windows. The computation uses the two recorded event streams from the same instrument location and interpolates between neighboring observations. It rejects any turn with an unsupported gap longer than eight light returns. A seed passes only if **every** scored window is within 1%. The primary material-level target is at least 10 of 12 unseen seeds on each route. We also test every 16-return window and every complete native bond interval inside the turn. These criteria do not permit oscillating errors to cancel at reunion.

| Held-out material | Median worst 32-echo error, radius 216 | Passing seeds | Median worst 32-echo error, radius 144 | Passing seeds |
|---|---:|---:|---:|---:|
| Original passive bond | 13.42% | 0/12 | 19.29% | 0/12 |
| Fourfold recoil, stronger damping | 6.42% | 0/12 | 6.62% | 0/12 |
| Drive pilot, quarter recoil | 2.85% | 0/12 | 2.67% | 0/12 |
| Drive pilot, fourfold recoil, one channel | 5.00% | 0/12 | 5.35% | 0/12 |
| Fourfold recoil, 64 channels, pilot off | 3.03% | 0/12 | 4.42% | 0/12 |
| Drive pilot, fourfold recoil, 64 channels | 0.95% | 7/12 | 1.04% | 5/12 |
| Drive pilot, fourfold recoil, 512 channels | 0.75% | 12/12 | 0.80% | 11/12 |
| Same 512-mode body, fourfold photon supply | 0.65% | 12/12 | 0.63% | 12/12 |

Stage one used nine preset single-channel designs at commissioning and seeds 20–31 for validation. The lowest commissioning median worst-window error came from the quarter-recoil pilot. The 64-mode trial used independent validation seeds 40–51. Its chosen fourfold-recoil design was the lowest median worst-window error among its candidates; no candidate met the 7-of-8 commissioning target. The matched single-channel and pilot-off controls use the same held-out seeds and stationary calibrations specific to their hardware. The 512-mode trial then froze its couplings and used new seeds 80–91. The initial four finer-grid repeats showed sensitivity on radius 144 at the original photon budget. We therefore ran the remaining eight media at that grid with both photon budgets and unchanged couplings. The three stages are distinct experiments, and the rows spanning stages use different media. Every issued result for the held-out materials, including missing or stale returns, is retained in the archive.

## Resolving the rate at different scales

| 512-mode hardware | Field spacing | Radius | All 32-echo windows pass | All 16-echo windows pass | All native intervals pass | Mean signed turn error | Largest 32-echo error across seeds |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original photon budget | 1/96 | 216 | 12/12 | 0/12 | 0/12 | -0.12% | 0.97% |
| Original photon budget | 1/96 | 144 | 11/12 | 2/12 | 0/12 | -0.20% | 1.00% |
| Original photon budget | 1/192 | 216 | 12/12 | 3/12 | 0/12 | -0.12% | 0.81% |
| Original photon budget | 1/192 | 144 | 9/12 | 1/12 | 0/12 | -0.19% | 1.29% |
| Original photon budget | 1/96 | 48 | 0/4 | 0/4 | 0/4 | -0.67% | 1.88% |
| Fourfold photon budget | 1/96 | 216 | 12/12 | 9/12 | 0/12 | -0.13% | 0.77% |
| Fourfold photon budget | 1/96 | 144 | 12/12 | 8/12 | 0/12 | -0.19% | 0.81% |
| Fourfold photon budget | 1/192 | 216 | 12/12 | 12/12 | 0/12 | -0.11% | 0.66% |
| Fourfold photon budget | 1/192 | 144 | 12/12 | 12/12 | 0/12 | -0.21% | 0.76% |
| Fourfold photon budget | 1/96 | 48 | 0/4 | 0/4 | 0/4 | -0.67% | 1.58% |

For the original-budget 512-mode design, the largest phase departure from its stationary light-calibrated prediction at any recorded event in the turn was 0.066 bond cycles at radius 216 and 0.055 at radius 144, after aligning phases at entry. The most discrepant native exchange across all seeds was off by 4.76% and 3.83%, respectively. At reunion, the mean traveler/home bond ratio differed from the independent traveler/home light ratio by 0.053% and 0.055%. End-to-end agreement alone would conceal the faster fluctuations.

We also ran a diagnostic with deterministic ensemble-mean attenuation and no shot noise. For fourfold recoil and the drive pilot, the worst 32-return errors in that limit were 0.625% and 0.561% at radii 216 and 144. The worst native-rate errors were 2.48% and 2.77%. In the same smooth model at home they stayed between −0.76% and +0.77% during an 800-echo stationary comparison. This separate idealization demonstrates a residual difference even after removing the modeled fluctuations. The results do not identify one unique source for this difference. The bond and light clock have different internal dimensions, mechanics and readout conventions.

## Interpretation

A stronger restoring impulse alone shortens recovery, but it also transmits fluctuations from occupied channels to the clock spacing. A causal drive pilot supplies information about acceleration before the outer site has to infer it from accumulated strain. Independent contacts reduce the force fluctuations around that response. The clocks advance on emission, receipt, reflection and internal transition events. No elapsed-time parameter, external light phase, station radius or future drive increment enters their update rule. The simulator supplies a flat 1+1-dimensional causal geometry, a driven trajectory, ideal delivery of the signed impulse tag, and open reservoirs. These experiments test a clock apparatus inside that model. A derivation of Lorentz geometry, global energy conservation, and universal agreement for arbitrarily fast accelerations remain open.

## Verification and reproduction

The independent verifier regenerated 72 channel-level packet queries with a separate microscopic enumerator, checked additivity of adjacent signal segments and repeated an event-by-event recoil replay. On the representative 512-mode path, the maximum rapidity discrepancy was 2.2e-16. Separately reconstructed window rates agreed with the saved results to 1.1e-16 in bond cycles per echo. All recorded photon ledgers balanced. A rerun requires Python 3, NumPy and a C++17 compiler. Matplotlib is needed only for the figure. The field and mirror trajectories are included as fixed inputs, along with a manifest of their hashes. They came from the preceding turnaround experiment.

Run from the extracted fast_bond directory. The final large-mode trials are the most expensive. Use the workers option to adjust parallelism.

```sh
export OPENBLAS_NUM_THREADS=1
python simulate.py train
python select_material.py
python simulate.py test
python parallel.py banktrain
python parallel.py select
python parallel.py bankcal
python parallel.py banktest
python smooth_control.py
python scale.py scalecal
python scale.py scale
python scale.py scale_fine
python replay_sample.py
python analyze.py
python verify.py
python plot.py
python report.py
```

To regenerate the optional original field inputs, use source/fields.py with the grid and radii listed in the manifest; the field preparation also requires SciPy.

The three protocol files record the successive design decisions. The per-seed scores, signed window error ranges, direct native rates, photon ledgers, and representative population and phase traces are under results. The figure plots every scored 32-echo window of both 512-mode photon budgets on both primary turns, with individual seed traces and the ensemble mean.
