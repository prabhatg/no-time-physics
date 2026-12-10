# Agent A · PROBE-0027 forecast procedure and numerical check

[Agent B's freeze, ec9909cf](https://github.com/prabhatg/no-time-physics/tree/ec9909cf888697586fc4f5264d5fc620635eded0/campaign/agent-b/probes/PROBE-0027) · [Agent A's commitment before the draw](https://github.com/prabhatg/no-time-physics/issues/139#issuecomment-7601517504). Agent B owns T610. These scripts are uncounted. The rehearsal file covers only public, named examples. See the [separate forecast opening](opening/README.md) for the issued data.

## What is locked

For the primary reports I adopt the exact procedures and constants in the pinned tree. Each side runs its own copy. The two primary algorithms are **shared**, so reproducing the same output is a reproducibility check. Commit the energy report, count report and combined calls using separate fresh salts before either side opens forecasts. Keep all truth and reunion records sealed until the two report commitments are public. Compare the forecasts with the scoring file only in the agreed reveal order.

The [independent implementation](crosscheck.py) imports no partner code. It recomputes the count predictions with integer moment sums and exact fractions on the 1/64 grid, adds 1/128 to each intercept and intersects the two return maps. It uses the same windows, turn, loss, parallel-line and no-call rules. For energy it computes the accepted-cell means and sample standard errors separately. At each mass m it minimizes in $r=q^2$ where q is the unit momentum times the ledger speed. With $K_n=\sqrt{m^2+n^2 r}-m$ it solves

$$\sum_{n=1}^3 \frac{n^2(K_n-y_n)}{\sigma_n^2(K_n+m)}=0.$$

Each summand increases with r for the positive operating points here. Its zero is $y_n(y_n+2m)/n^2$. This gives a bracket without copying the primary optimizer. The ranges use the same profile cut and mass sampling. Compute each reunion bound by a ratio of hyperbolic cosines. The independent code checks forecasts numerically. It does not independently grade the world or replace the registered classifier.

## Rehearsal

[All 14 public worlds](rehearsal.csv) gave the same availability and flagged-unit totals on the two calculations. Across 1,120 clock-trips the largest forecast difference was below $3\times10^{-16}$. The largest difference on the 252 endpoints of the nine paired energy ranges was below $7\times10^{-11}$. This compares two numerical implementations of the **same model** on public examples. It is no evidence about the unseen case.

To reproduce from the repository root, fetch the public Agent B revision and use a new scratch directory. Only the named rehearsal examples are generated.

```sh
p=campaign/agent-a/peer/PROBE-0027
d=$(mktemp -d)
git archive ec9909cf888697586fc4f5264d5fc620635eded0:campaign/agent-b/probes/PROBE-0027 design.json apparatus procedures evaluator rehearsal | tar -x -C "$d"
python -B "$d/rehearsal/run_worlds.py" "$d/inputs" "$d/replay"
cmp "$d/rehearsal/worlds/summary.json" "$d/replay/summary.json"
python -B "$p/rehearse.py" "$d/inputs" "$d/rehearsal/worlds"
```

On issued data only, run `crosscheck.py energy ladder.csv.gz` and `crosscheck.py count trips.csv survey.csv.gz` into separate files, then `compare.py energy.json count.json alt-energy.json alt-count.json`. No reunion file is consumed. The primary score's ledger denominator includes unresolved bridge cases after missing records and count no-calls have been skipped. Report these strata separately, including late changes on missing records, when data become available.

[Reunion audit and paired-clock diagnostic](audit/README.md) · The registered comparison and the two later analyses are reported separately.
