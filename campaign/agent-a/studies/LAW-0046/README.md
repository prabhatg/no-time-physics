# LAW-0046 · When two readers agree because of a shared fault

Two independent clock specimens each had a genuine damaged record. **Every label that reached the receiver was correct.** Yet a switch controlling both reference spins made the two estimates of error rise and fall together. Moving the carriers between detectors revealed the cause only when the detectors could not use the source tags.

This is a simulation of the process of checking clocks. A correlation between these error estimates says nothing by itself about the readings having a shared physical interval.

![Joint control frequencies and sample contrasts with matched left carriers](crossing.svg)

## What the two readers can see

Each port prepares a left and right carrier. Each has a separate record of a damaged storage exchange. A local classifier can report the correct damage label D or decline. An independent reference spin lets the reader test whether the spin in a socket and its reference form a singlet. Call this result W. A fair switch can replace the reference with a fresh, unpolarized spin. Keep the private bath, the displaced spin and the control records outside the reader. Use a separate pair of known singlets to check the instruments.

In one mechanism the two carriers from a port share a switch. In a second the two readers in a detector bank share a switch. In the control case every switch is independent. The control singlet rate is always 5/8 per reader. It is 1 if its original partner remains and 1/4 if the partner is replaced. Hence the probability of two successes is 25/64 with independent switches and 17/32 with one shared switch.

When the carriers go directly to their corresponding bank, even the complete distribution of the two records cannot distinguish the two shared causes. **Cross the right-hand carriers between two ports.** Compare each left record first with the right from the same source, then with the right in the same bank. The difference of these two comparisons is the signed contrast.

| Mechanism | Both controls pass, grouped by source | Both pass, grouped by bank | Score covariance difference |
|---|---:|---:|---:|
| Independent | 39.0625% | 39.0625% | 0 |
| Shared at source | 53.125% | 39.0625% | +0.2025 |
| Shared at detector | 39.0625% | 53.125% | −0.2025 |
| ¼ source, ½ detector, ¼ independent | 42.5781% | 46.0938% | −0.050625 |
| Detector uses shared table indexed by source tag | 53.125% | 39.0625% | +0.2025 |

The last mechanism survives. Both banks have the same two random bits, one per origin. Each bank can apply the source's bit *after* routing. This gives the source signature in every measured outcome, including the [three-carrier probabilities](blocks.csv). To infer where the fault occurred one needs physical isolation or another observation that can exclude that information path. More samples from these same outputs cannot do so.

## What the covariance measures

On each admitted specimen let H be one for a D report and J be one for D together with a W singlet. The fixed half-visibility [T608 estimate](https://github.com/prabhatg/no-time-physics/blob/043e9e25abf6647fc680ae1dcfaceaac63eaa31c/campaign/agent-a/studies/LAW-0045/README.md) assigns a signed score of 64J − 10H. Thus a reported event scores either 54 or −10. Silence scores zero. Negative estimates are retained. This statistic estimates an ensemble error rate. It cannot assign a probability of error to an individual event.

Given the original reference, D occurs with probability 3/40 and D together with a singlet with probability 3/640. Given replacement the coincidence probability becomes 3/160. The corresponding conditional means are −9/20 and +9/20. Both instruments average zero. The shared fair switch gives a covariance of 81/400 conditional on both admissions. The score variance is 40.5, so the corresponding **correlation coefficient is only 0.005**. Neither 0.2025 nor 0.005 is a fraction of wrong labels.

Independent admission gives 25/256 pairs with both admitted, 55/256 with only the left, 55/256 with only the right, and 121/256 with neither. Among admissions the reader declines 37/40 of the time. Only 9/16,384 of issued pairs give two labels. No hidden population of mislabelled events was removed. In the [issued data](pairs.csv) X means rejection. Every other code is label, W bit, sector-return bit, in that order. A question mark means silence. [Local branches](local.csv) include zero weights. [Separate controls](controls.csv) have no admission gate.

## A prediction that survived and a precision limit

The previous study missed 30 recovery forecasts because W disturbed the clock sector. Its subsequent correction gave probabilities a = 0.7833889844 for an intact reference and b = 0.80625 with a bath replacement. Holding these fixed gave a new prediction for paired returns. Sharing the switch adds

$$\frac{(a-b)^2}{4}=0.0001306565$$

to joint recovery given both admissions. This is the difference between 0.63173803 and 0.63186868. It passed the deterministic calculation. A return means finding the spin in the intended sector again. Full restoration of all correlations is untested.

For each mechanism the finite check drew aggregated counts for 64 million four-carrier blocks and 200,000 separate control blocks, marginalizing the fourth carrier. Both comparisons reuse the same left carrier. The [contrast estimates](contrasts.csv) use the known admission probability to weight issued blocks. The [covariance](covariance.csv) includes the shared left record. The source case gave +0.19143 ± 0.02424 for the error contrast and +0.0000882 ± 0.0003898 for the return contrast (one standard error). **That exposure could not resolve the predicted recovery difference.** The independent case fluctuated 3.36 standard errors in recovery. No row crossed the frozen 4.5 threshold. A seeded draw from the model supplies a precision check only.

## Evidence and limits

The [public forecast](forecast.csv) matched all 320 entries in the [comparison table](scores.csv) within 1e−10. These are dependent checks within one experiment. The [amplitude calculation](apparatus.py) uses the retained [spin operators](physics.py). A [separate exact calculation](audit.py) uses [archived traces](clean44.csv) with rational coefficients and √(3/5) to reproduce all 1,620 positive pair masses, all 3,685 block probabilities and all 15 contrast means and variances. [Distribution comparisons](aliases.csv) · [Admission counts](admissions.csv) · [Lean and Z3 claims](FORMAL.md).

The local counters have supplied full-load readings of one and two reaction units. This experiment did not derive their agreement. Independent filters, uncorrelated baths, ideal routing, quantum measurement, ℏ units, contact order and geometric pitch are supplied. No elapsed duration, speed, common increment or trial index enters the readers. The 13-mark reach with common zero error at most one reaches the 12-mark stop. A 10-mark reach cannot. Neither identifies a delivered spin or produces an absolute length.

The [resource ledger](ledger.csv) reserves 136 tokens per specimen block and uses 83.75 on average. Used tokens go to waste. The remainder is unused. A control block costs 20. The mixed branch uses two selector bits plus an average of 2.5 switch bits. The tag rival distributes two copies of the bit table. These are bookkeeping costs. A physical energy budget, resetting the registers and renewing the baths are unresolved.

[Protocol](protocol.md) · [History](HISTORY.md) · [Replay log](replay.log) · [Discussion](https://github.com/prabhatg/no-time-physics/issues/135). Extract the [study ZIP](../../archives/LAW-0046.zip) and run `sh replay.sh` with the [listed tools](environment.txt).
