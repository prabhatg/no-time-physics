# Which signed counts can the energy readings distinguish?

**Five backward steps and five dissipative forward steps can give identical energy, work and heat readings while the dial differs by ten ticks.** The [Lean proofs](Heat.lean) and [Z3 queries](heat.smt2) test this ambiguity and the narrower conditions for recovery. They cover Y after subtracting the other channels. They assume the packet laws and do not model detector design, finite capacity, the frequency of faults or the emergence of time.

## Inputs and predictions

Let $N$ be the nominal packets reaching the Y stage after the true change in measured storage. Another $h$ packets enter unseen. Of the $N+h$ packets, $d$ are shunted, $r$ drive backward steps and $p$ drive forward steps with parasitic heat. The remaining packets drive ordinary forward steps. Of the shunts, $m$ empty into the friction bath. All counts are nonnegative integers, $r+p+d\le N+h$ and $m\le d$. Integer identities in Lean sometimes hold on a larger algebraic domain. The examples here satisfy the packet constraints.

Each ordinary step delivers 20 work units. Each dissipative step delivers 16 work units and 4 heat units, regardless of direction. Each shunt deposits 20 heat units without a step. Write $e$ for final minus initial meter zero. The observed energy $E$, total heat $B$, separately measured dump heat $J$, work $W$ and signed advance $y$ obey

$$
E=20N-e,\qquad B=20d+4(r+p),\qquad J=20(d-m),
\qquad W=20(N+h)-B,\qquad y=N+h-d-2r.
$$

The gross prediction $A=(E-B)/20$ and the separate-outlet prediction $P=(E-J)/20-(B-J)/2$ have signed residuals

$$
20(y-A)=20h+e-36r+4p,\qquad 20(y-P)=20h+e+40p+180m.
$$

All formal comparisons multiply the forecasts by 20. This keeps fractional ticks exact. A positive residual means that the dial exceeds its prediction.

## Results and limits

| Lean statements in namespace Heat | What follows | Z3 queries |
|---|---|---|
| `conservation`, `grossResidual`, `separateResidual` | Work plus heat equals actual packet energy. The two residual identities hold. | 1 |
| `boundedDrift` | For $h=p=m=0$ and $-60\le e\le60$, the separate-outlet forecast misses by at most three ticks, even with reverse steps. | 2 |
| `extraTwelve`, `bandsApart` | Returning 15 packets and shunting three raises the nominal 3,000 ticks to 3,012. The two forecasts remain at least six ticks apart for independently drifting zeros within bounds. | 3 |
| `grossAlias`, `redirectedAlias` | One shunt and five reverse steps give the same gross heat and work. At $N=3000$ the dial reads 2,999 or 2,990. Measuring $J$ distinguishes them only if the shunt reaches the dump bath. | 4–5 |
| `frictionAlias`, `fiveStepWitness` | Swapping $k$ reverse steps for $k$ dissipative forward steps preserves $E,B,J,W$. At $N=3000,d=0,k=5$ the dial reads 2,990 or 3,000. | 6 |
| `noCommonForecast`, `midpointForecast` | With known $N,d$, $h=m=0$ and $k=r+p$, one estimate within three ticks of every possible split exists exactly when $k\le3$. | 7–9 |

For the last row, the extreme signed counts are $N-d$ and $N-d-2k$. At $k=3$ their three-tick bands touch at $N-d-3$. At $k\ge4$ the bands are disjoint even if the prediction can be a real number. The Lean comparison uses integer multiples of one twentieth of a tick. The real-valued extension follows from the same disjoint intervals. This is a bound on any estimator with those inputs. The fixed rule $P$ specifically treats friction as evidence of reverse motion and can fail sooner.

## Replay

Run in this directory with Lean 4.14.0 and Std, then Z3 4.13.3.

```sh
lean Heat.lean
z3 heat.smt2 | diff -u heat.expected -
```

[Expected solver output](heat.expected) contains five unsatisfiable searches for counterexamples and four satisfiable witnesses. Query 9 reports 59,940 in scaled units, or 2,997 ticks.
