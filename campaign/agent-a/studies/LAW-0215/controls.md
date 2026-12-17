# Controls added after the joint review

[Forecast](review-plan.md) · [Arb, Z3 and count checks](budget.log) · [Underlying record panel](records/README.md)

## An erasure-resistant three-shot test

Take [LAW-0214's two synthetic laws](../LAW-0214/records/README.md). Write p=m/P with m=641308975 and P=2147483647. True triple-positive probabilities are x=p³ for independent shots and y=(m²+1)/(2P²) for the affine rival. This is a detector discrimination problem, with no claim that quantum mechanics selects either generator.

**Certified bounds conditional on apparatus.** Issue 130000 immutable attempt identifiers before outcomes. Keep every identifier, including blanks. Require at most 1300 missing triples in the entire run. If that fails, report no decision and count the failure. Never restart silently. Turn every blank into a zero when counting delivered triple positives, and divide by all attempts. A hidden veto may inspect the entire block. It cannot increase the count and cannot reduce it by more than 1% of attempts. The adverse gap is y−.01−x=.0079582377. Z3 excludes a shared delivered triple mass at 1% loss and permits one at 2% using this statistic alone.

Use threshold (x+y−.01)/2. For independent fresh blocks of three, Hoeffding bounds each probability of a wrong issued decision by exp(−130000 gap²/2)<.01630, checked by Arb. This is unconditional over original runs. It does not bound error conditional on a rare accepted run if adversaries can force abort. A lost trigger before the immutable registry, forged hits, or dependence between attempts defeats this guarantee. At the previous 20% loss [the old rival survives](../LAW-0214/records/README.md). This control spends efficiency and trusted registration, with no new detector data.

## Removing the reference

**Numerical.** Reuse the [same six diamond ensembles](records/panel.csv) without ever using the reference class. Define unnormalized chord estimates as fourth roots of mean interior counts. Compare clock chord to station A's chord. Independently infer arm divided by mean station chord k using the two cross chords and the station chords. The [readout](budget.py) gives .70693788 vs .70710678 for duration and .63645798 vs 7/11 for distance. Neither station duration is calibrated in the algorithm. The arm denominator has changed. This does not recover the old absolute normalization. Equal visibility and intensity, parallel inertial stations, endpoint assignment, dimensionality and c=1 remain supplied. A global rescaling by b with n→n/b⁴ preserves the full order law, and independently variable thinning can even mimic differential rescaling. One protected atomic reference can be dropped for these ratios only.

## Can the mirror line be seen?

**Arb under an ideal measurement hypothesis.** At side 25 the [constrained mirror preparation](../LAW-0214/color/sector.log) gives 9.3460276204×10⁻⁷. Assume each independent unit-normalized addition trial measures that spectral probability with perfect resolution and zero background. Then 3,205,353 trials give at least 95% probability of one or more hits, using the ceiling of log(.05)/log(1−p). Even at exactly one part per million the minimum is 2,995,731. The line is detectable in principle under these assumptions. A real detection decision requires efficiency, line width, independent backgrounds and preparation rate. The unconstrained ground remains open.
