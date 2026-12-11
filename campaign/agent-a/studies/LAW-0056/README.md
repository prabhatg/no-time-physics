# T619 · Two private clocks at an absorbing boundary

**At eight rail marks, a signed rotor averaged 63.73 turns and a reversal counter averaged 63.89. Just 1.44% of delivered pairs agreed within 0.01 turn.** The two devices share a boundary design. They receive no common sequence of events. The result is about the statistics of separately delivered records. Nothing establishes that the two devices experienced equal durations.

![Distribution of readings and the effect of fuel depletion](comparison.svg)

## Why the averages line up

Place A eight short links from either exit, and B four longer links from either exit. Both start at the centre of their own track and choose their own moves. A spins by +3 or −1 turns with equal probability per reaction. B produces a mark only when reversing direction. Neither hears from the other. Each end socket seals the local record before comparison. A traveller with no fuel left inside the track is missing from the socket sample. Its last local state is still in the audit.

For an unbiased walk, the next squared site index has conditional expectation

$$[(x+1)^2+(x-1)^2]/2=x^2+1.$$

Consequently the expected number of moves to first exit at either ±m is m². One can sum the conditional identity up to any finite fuel cap. The probability of needing more moves falls geometrically in blocks because each interior site has a strictly positive chance of reaching an end within 2m moves. In the limit the terminal squared label is m². A's expected signed reward per move is one. B reverses with probability one half per move in the ordinary material, even conditional on the previous heading. A calibration on a four-mark arm sets eight turns per B product. The ideal means therefore agree at L² because B has half as many sites to cross and earns four times as much per move on average. This derivation uses the supplied transport law and the fixed ratio of pitches. Neither clock reads the site index.

In the eight-mark finite run, the expected numbers of moves per issue were 63.962 and 15.997. There is no hidden condition of equal moves. The generator uses private fuel as an exhaustion limit. The backward calculation uses remaining fuel to evaluate all possibilities, not to coordinate the clocks. The time at which the two sealed records are compared is absent.

## Primary results

Each row describes model probabilities from exact forward weights. The two mean columns condition on both records arriving, and are in calibrated turns. The delivery column counts all issues. All ten settings, including the calibration and additional memory controls, are in [scores.csv](scores.csv).

| Route | Both delivered | Mean A | Mean B | Individual matches among deliveries |
|---|---:|---:|---:|---:|
| Four, calibration | ≈100% | 16.000 | 16.000 | 5.31% |
| Six | 99.9998% | 35.999 | 36.000 | 2.36% |
| Eight | 99.904% | 63.728 | 63.888 | 1.44% |
| Twelve | 92.522% | 126.482 | 130.863 | 0.74% |
| Eight, depleted supplies | 45.203% | 34.044 | 34.595 | 2.58% |
| Eight, stretched to twelve marks | 99.904% | 63.728 | 63.888 | 1.44% |
| Four followed by four | ≈100% | 32.000 | 32.000 | 2.91% |
| Eight, persistent B | 99.927% | 63.728 | 48.000 | 1.21% |

**Selection changes the conclusion.** At six and eight both means transfer to within 1% of the ideal target. At twelve they miss both the target and each other. With low fuel the difference at eight remains under 0.64 turn even though both means are about 30 turns too low. Counting every issued pair, only 1.17% both arrived and agreed in the depleted run. On ordinary eight, 1.4422% of all pairs arrived and agreed. The assigned lattice makes the 0.01-turn test exact equality. Even a relaxed ±6-turn test retains only 10.03% of delivered ordinary pairs. The last comparison was added after scoring.

**The physical ruler can disagree.** Stretching each link by 50% at fixed connectivity changed the survey from eight to twelve marks while leaving all clock output distributions unchanged. The new target from physical span squared would be 144. Independently rebuilding the twelve-mark track with its original pitch changes the count. The ruler and the link lengths are supplied here. This does not derive length.

**A junction changes the process.** Stopping and recentering at a second independent four-mark section gives 16+16. A single eight-mark section allows long excursions back through the centre and gives 64 ideally. This is a comparison of different physical preparations at equal added span. It does not show a failure of addition on an unchanged trajectory.

## Two copies and a misleading shared reference

For independent copies A′ and B′ within the same route, let C be the mean squared difference of A and B, and H half the sum of the two within-material mean squared differences. With independent recording, C−H equals the squared mean gap. For eight the values were 6371.700 and 6371.674 turns². The gap in means is small compared to the variation of individual records. At four the adversarial reader adds two turns to B, then adds the same random offset of variance two to both readings at each dock. The gap diagnostic becomes effectively zero, while re-pairing independent docks gives four turns². Identical readings can appear more precise when errors are correlated.

**Post-score precision check.** With n independent delivered pairs, the mean square of the difference of their two sample means is H/n plus the squared bias. At eight it takes 16,603 delivered pairs to bring that root mean square within 0.64 turn. This is an expectation, not a confidence level. At twelve the bias alone exceeds 1% of 144, so no amount of averaging suffices. [Audit](audit.txt)

## A second prediction from the failure of universality

Keeping direction with probability 3/4 instead of 1/2 gives 48 at eight after calibrating the same short-route mean. After scoring the primary cases we [registered a follow-up](extension.md) before running it on four new homogeneous materials and a layer change. This separate calculation takes the infinite-fuel limit. For constant reversal probability p, incoming direction h and β=1/p−2, the conditional mean increase of x²+βxh is 1+β. At exit xh=m. Multiplying the expected number of moves by p gives the reversal count. After the four-mark calibration the reading is 8pm(m+β), where m=L/2. Eliminating p gives

$$3B(8)=8B(6)-96.$$

The [independent first-step equations](layer.py) gave the predicted values 44.8, 56, 74⅔ and 83.2 exactly for p=1/5, 3/8, 2/3 and 4/5. A changed material at the last pair of interior sites left B(4)=16 and B(6)=36 untouched. Extrapolating the homogeneous law gives 64. The actual answer was **136/3 ≈ 45.33**, as predicted by the local flux balance. [Exact layer results](layer.csv). This shows why a calibration can travel across a uniform material and fail in a new layer.

## Reproduction and limits

[Protocol](protocol.md) · [inputs](cases.csv) · [forecast](forecast.csv) · [summary](summary.txt) · [delivery and failure distributions](distributions.csv) · [formal scope](FORMAL.md) · [history](HISTORY.md) · [issue](https://github.com/prabhatg/no-time-physics/issues/166)

Run **sh replay.sh** in a fresh extraction. The [generator](apparatus.py) reconstructs raw.csv with 14,748 weighted records and verifies its [digest](raw.sha256). The full raw table is generated locally and omitted from the download. Weight denominators are the sums for each route, clock and variable. These are marginals, not joint microstate samples. The joined case stores one leg and convolves two independent copies. The score uses integer weights and rational arithmetic. All 140 registered moment comparisons passed against floating-point forecasts at 10⁻¹⁰ scaled tolerance. The audit independently counts first exits by path subtraction and checks the stopped moments, including failures.

A fuel unit is spent per move. Latches spend one more per leg even if no record arrives. For ordinary eight, expected heats including latches were 64.962 and 16.997 units. Fresh memory, reset of external records, route construction and subsequent transport of sealed records are outside the model. There is no microscopic work law or empirical evidence here. Neither a shared duration nor a common trajectory follows from the equality of these averages.

**Does a longer track help?** In the unlimited-fuel ordinary model the root mean square difference divided by the common mean approaches 2/√3. The [post-score derivation](precision.md) separates the noise of each counter from the noise of its motion. An [exact independent calculation](precision.txt) checks eight sizes.
