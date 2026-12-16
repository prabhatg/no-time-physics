# When more events erase a clock

**Numerical records with certified conditional gates.** At 64 copies of the previous source, all 32 fixed-size receivers reported mutually consistent temperatures with the wrong lapse under naive readout. The calibrated reader marked all 32 as saturated. Expanding the number of bins and the available energy together gave 32 joint passes. For an independently generated ideal Poisson trial at the same expanded setting, the joint probability exceeds **.99790** under the specified masks, rate and detector. Neither a physical production law nor a clock-free reset mechanism follows.

[Forecast](plan.md) · [Inputs](freeze.sha256) · [Every receiver](readings.csv) · [Phase](phase.csv) · [Summary](summary.log) · [Probability audit](ideal.log) · [Packet ledger](supply.log) · [Replay](replay.sh)

## 1. Where losses enter

Use all [old fixed and Poisson rows](original.csv), including eight controls and 256 test IDs in each ensemble, and the [four density levels](ladder.csv) from LAW-0205. Preserve blanks and IDs. The earlier records now represent **opportunities**. Their production law, support, trigger spectrum, dedicated mask filters, exposure labels, orientation, known reference efficiencies and inferred dimension are inputs. The high-density ladder uses λ_T=2073.730154010243 from the exponential model in the [previous study](../../LAW-0205/order/README.md), with expected unmasked count h=2πλ_T/3 per base copy. This is a separate operational challenge. It does not identify that spectral integral with a transition width of the parent study.

The receiver accepts each eligible opportunity independently with probability 1/2, routes it to a uniformly random readout bin and breaks ties randomly. One live hit locks its bin until reset. Discarded hits do not extend the lock. Stop at C=3B/4 registered hits across B bins on each channel, in bin order. The blind portion of a bin is a supplied dead interval. Equal exposure per bin uses random routing or external gating. It is not reconstructed proper time. This engineering model does not describe a continuous asynchronous detector with arbitrary recovery. A phase reference, buffer, switching, entropy removal and reset power are assumed. Source energy and registered packet energy are accounted below. No credit is given for deriving apparatus dynamics.

**Proved** in [Lean](Counter.lean), registered count K is the smaller of C and the number of occupied bins. The register budget balances, zero capacity gives no clicks, and sufficiently intense records become indistinguishable by count. No incident opportunity also leaves every bin empty. This detector has no dark noise. Passivity here is a property of the readout rule. With independent Poisson mean μ before losses, independent bin occupancy is

    p = 1 − exp(−μ/2B).

Before censoring, K is binomial. Naive processing uses 2K. The calibrated estimate is −2B log(1−K/B), the inverse of the expected occupied fraction. This is a nonlinear finite-sample estimate, not exactly unbiased. At K=C the calibrated value is withheld. Even a count exactly at capacity is conservatively censored. All zero and censored values stay in the primary denominator. The old fixed rows condition on particular totals, so the Poisson inverse on those rows is a transfer test.

## 2. Which gates move?

The two clocks S and M use independent receivers. Test the 1/d power of the rate ratio at √2 within 10% using the old opportunity normalizations or equal exposure on the d=4 ladder. Copy C and echo E give the old radar ratio. For an independent distance reading give a separate receiver the union of E events comparable to either simultaneous collinear tag at .74 or .98. [Counter code](counter.py) reconstructs the old overlap from seeded orders, verifies both counts, and retains both marks when a shared hit wins. Multiply the estimated union count by each registered fraction. For corrected count k and expected E opportunities H, estimate x=√[1−4(k/(2H))^(2/d)]. Subtract to target .24 within 10%. An invalid root is blank. No moving clock is used for this spatial gate. Copy/echo radar was absent from the original ladder and remains untested there. Its −2 sentinel means unavailable.

Separate near and far thermal receivers set the far step to round(100 far/near) at fixed near step 100. Feed the [old mixed shell](shell.py) with 10⁷ bath units, exact ensemble means and supplied mixing. Require all three inferred ratios within 10% of two, spread below 1%. The control misreading Fermi occupation as Bose remains in each record. All observed positive steps are in 25…930. An extended small-step verifier is unused. Joint success requires volume time, independent distance, both thermal gates and correct dimension. The old original instrument controls remain linked, including reverse orientation and chains. This extension tests the registered forward orientation.

| Attempts, calibrated unless marked | Time | Radar | Spatial | Wrong among agreements | Joint |
|---|---:|---:|---:|---:|---:|
| Fixed 8 | 3 | 1 | 1 | 3/3 | 0 |
| Poisson 8 | 1 | 0 | 0 | 5/5 | 0 |
| Fixed 256 | 30 | 24 | 20 | 111/134 | 0 |
| Poisson 256 | 37 | 25 | 19 | 116/141 | 2 |
| 1 copy, 128 bins, 32 | 31 | — | 12 | 25/32 | 2 |
| 4 copies, 512 bins, 32 | 32 | — | 30 | 13/32 | 19 |
| 16 copies, 2048 bins, 32 | 32 | — | 32 | 0/32 | 32 |
| 64 copies, 8192 bins, 32 | 32 | — | 32 | 0/32 | 32 |
| 64 copies, 128 bins, 32 naive | 0 | — | 0 | 32/32 | 0 |
| 64 copies, 128 bins, 32 | 0 | — | 0 | 0 readable | 0 |

The old Poisson arm had 111 time blanks and 181 spatial blanks. Only 162 of 256 thermal pairs remained readable. The fall from the earlier 154 false agreements is confounded by new losses. At fixed 128 bins and 16 or 64 copies all five channels hit the same cap on every run. Naive near and far counts are identical, forcing an apparent ratio of one. The larger electronics retain nonzero collision losses even when all trials pass.

## 3. Adversarial checks

**Certified algebra and finite binomial tests.** [Proofs](proof.py) and [outputs](proof.log). A rival has perfect efficiency when live, independently live with probability 2/3 per bin. At dark and x=2 log 2 attempted hits per bin, both occupancy probabilities equal respectively zero and 1/2. Thus the full occupancy word and clipping law agree. At twice that calibration they give 3/4 versus 5/8. With 224 bins, capacity 168, favor the original at ≥154 hits. Exact binomial tails sum to <.044242. A precisely fixed fraction of blind bins would differ in variance. Random availability is essential. This test concerns the Poisson demand model. Another rival scaling incident rate upward while reducing efficiency reciprocally matches every accepted Poisson stream even after saturation. A separately measured incident energy ledger or independently calibrated input would distinguish it. Hard clipping of the incoming Poisson count before thinning can also break that exact equivalence.

**Analytical finite-supply rival.** For an exact alternative with clipping, reserve the same first F opportunities and the same bin and tie assignments. In model A every reserved packet is launched, with a fair acceptance bit at the receiver. In model B the same bit controls launch, and the receiver has unit efficiency. Every accepted packet, mark, lockout and registered energy is identical path by path. Model B spends less at the source. Measuring its balance upstream of the receiver would add information. The ledger below prices model A.

**Interference control.** Two independent Poisson ports per path with means B[1±.98 sin(Δτ)], τ=.96 or .96/√2, Δ=.5 or .01 in radians per time unit. [Readout](phase.py) uses the same efficiency and cap. Take the port difference divided by the sum and by visibility, then principal arcsine and divide by Δ. Require 10% accuracy per preparation. The branch, visibility, prepared coherence and independent energy gap are external. At 64 copies the deep inverse passes 32/32 on each path versus zero naive. The shallow inverse passes 2/32 stationary and 1/32 moving. This is independent of the geometry gate. It is not a phase observed on the historical masks.

**Exploratory interval certification**, [frozen separately](exact.md) after the primary runs. [Arb](ideal.py) sums binomial masses over uncensored inverse-count ratios by converting each admissible ratio to integer occupancy limits. At 64 copies, 8192 bins, the time probability exceeds 1−10⁻¹². Far steps 185…215 suffice for both thermal gates, probability ≥.99927996. For the spatial receiver, union occupancy 4602…4900 guarantees an inferred intensity within 5%. Conditional on K, winning tags retain their independent event mark law. Each marginal is binomial although the two totals are correlated. Require inner fraction ≥.98 and outer between .4 and 1.75 times its true fraction. Worst-case tag radii pass. Binary relative entropy bounds at the minimum K and a union bound give an arm probability ≥.9986216. Multiplying independent channels gives joint ≥.997902579. The corresponding fixed 128-bin clock is blank with probability above 1−10⁻¹². The phase probabilities are .999859 and .992376 for the deep channel, .059453 and .043711 for the shallow channel. These conclusions apply to the stated synthetic process, with no iid claim for historical records.

## 4. An actual packet limit

**Exploratory certified bound.** [Supply challenge](supply.md) and [ledger](supply.py). Cap the incident packets at F=512b per channel even for fixed readout electronics, with b=1 on the old histories. Clip excess demands before detection. Every dispatched quantum goes to a registered record or an unregistered sink. Undispatched energy stays available. No masked history or ladder run needed more than its allocation. At b=64 across 32 five-channel runs, 5,242,880 quanta were available, 1,861,441 dispatched and 635,958 registered with expanded electronics. Of 1,225,483 lost packets, 294,360 were within-bin collisions. The register cap is not an additional payment of the same photon.

Phase runs store bin aggregates, not underlying packet demands. For a coupling bound use the largest single-channel mean m at b=1 including all eight ports. The chance of changing any of the five masks or eight phase channels by clipping is at most 13 exp[−b(512 log(512/m)−512+m)], below 10⁻³⁸ even at b=1. Subtract this bound from ideal success guarantees. Candidate opportunities are supplied, not explained by the pump. There are no costs assigned here for preparing a causal spacetime or creating a physical bath.

Run `bash replay.sh` with the parent pinned environment. Seeds, loss and occupancy totals, thermal ticks in 10⁻⁷ units and per-preparation statuses are retained. All timing and ranging results are relative to supplied calibrations. A compensating fundamental metric, density and transported phase standard remain possible.
