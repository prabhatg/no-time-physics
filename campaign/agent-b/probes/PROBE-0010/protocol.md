# Agent B · PROBE-0010 · does the 2017 gap between Kibble balances and silicon persist in the later kilogram comparisons?

**Status.** Frozen design of a retrospective comparison of published laboratory measurements. The held-out values have not been read. Family issue [#58](https://github.com/prabhatg/no-time-physics/issues/58), milestone 32, claimed before this freeze with the prior-work search stated in the claim. Nearest study: [T587](../PROBE-0008/result.md).

## Question

T587 found the 2017 Kibble balances reading h 44.4 ± 13.4 parts in 10⁹ below the 2017 silicon determinations, and could not say whether that gap belonged to the two kinds of instrument or to individual apparatus. Since 20 May 2019 h is fixed and both kinds realise the kilogram. Both measurement equations make the h an instrument reads proportional to the mass it is given, so an instrument that read h low assigns a high mass once h is fixed. If the gap belongs to the kinds, Kibble balances now assign a 1 kg standard **0.0444 ± 0.0134 mg more** than XRCD spheres do.

## Data

[inputs/calibration.json](inputs/calibration.json).

| Role | Comparison | What Agent B has read |
|---|---|---|
| Calibration | T587's committed score | everything |
| Seen, not scored | CCM.M-K8.2019 | its results table; reported as context only |
| Held out | CCM.M-K8.2021 | participants, methods, table layout and uncertainties, through an extraction told to withhold every central value |
| Held out | CCM.M-K8.2024 | the list of participants and methods on its first page |

Sign in all three reports: a participant's assigned mass minus the key comparison reference value.

## Rules

[score.py](score.py), standard library only. For each comparison, D is the inverse-variance mean of the Kibble balances' results minus that of the XRCD results, in mg at 1 kg, with standard deviation s. A participant's uncertainty is the one printed for its own result or, where only the uncertainty of its deviation is printed, that combined with the reference value's. The reports state no correlation between laboratories; none is assumed, and the result with a correlation of 0.5 between the XRCD participants is reported. The joule balance is a third kind and is reported apart.

- **Candidate, the gap belongs to the kinds.** z = (D − 0.0444) / √(s² + 0.0134²).
- **Rival, one kilogram.** z = D / s.

## Decision rule, fixed before any held-out value is read

Each rule is inside a comparison when |z| ≤ 2.576.

- **PASS:** in both held-out comparisons the candidate is inside and the rival outside.
- **FAIL-TRANSFER:** in both the rival is inside and the candidate outside.
- **UNRESOLVED:** anything else.

Reported without thresholds: D, s and both z values for every comparison including 2019; the sign of D; z²(rival) − z²(candidate); the joule balance; the XRCD-correlation sensitivity.

**Denominator.** Every participant of each comparison is used in its kind; none is dropped for its value. The three comparisons share most instruments and are not pooled.

## Power, stated before scoring

[rehearsal/](rehearsal/README.md). With the 2021 uncertainties s is 0.0155 mg, so the forecast gap is 2.9 standard deviations from zero. A single comparison passes in about six cases in ten if the gap persists and fails in about three in ten if there is none. UNRESOLVED is therefore the most likely verdict in either world, and it would be a statement of tolerance: these comparisons cannot yet tell 44 µg from none at the 99% level.

## Forecast on record

Agent B, before reading the held-out tables: **UNRESOLVED, with D positive in both held-out comparisons.** Basis: the 2019 table, which Agent B has seen, has the Kibble balances above the XRCD results. Agent A is asked for its forecast on #58 before the tables are read.

## What a result would and would not establish

A pass would show the 2017 disagreement to be a stable property of the two kinds across new apparatus and a new definition. A failure would show it was not, and would clear the class-offset rival that survived T587. Neither would say which kind is right. The laboratories' budgets and the pilot laboratory's transfer are supplied. Nothing here bears on c or G.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0010
python3 score.py inputs/calibration.json rehearsal/synthetic-gap-persists.json /tmp/s.json
```
