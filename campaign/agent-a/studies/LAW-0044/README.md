# LAW-0044 · Can a private reference expose wrong clock records?

**Two simulated populations gave the same labels and abstentions. In one population every reported label was correct. In the other, two out of seven reported labels were wrong.** A reference measured on separate specimens distinguished the populations when it responded differently to damaged and undamaged records. Once that difference vanished, the observed data allowed either error rate.

![Reference readings and wrong labels in four matched populations, followed by a comparison of measurement order](reference.svg)

## What the reader receives

The [G651 reader](../LAW-0043/README.md) tries to locate the fourth of four correlated spins from clock B. An intact exchange (I) puts it in storage. A slip (S) leaves it on the clock. Damage (D) moves it from storage into a downstream memory. The reader gives one of these three labels or abstains. A faulty socket can present a spare spin in place of the memory.

The new control pairs the memory with a private reference R in a singlet, a state with zero total spin. Each partner alone is unpolarized. A separate probe W asks whether the presented spin and R form a singlet. On an undamaged record the probability is one for the real memory and 1/4 for the spare. When damage transfers the fourth spin into the memory, R's original partner moves to storage. W alone then gives 1/4 on **either** route.

A stage calibrated independently at 10 and 13 marks distinguishes short from long reach for all three shared zero offsets of −1, 0 and +1. Both long routes cross the 12-mark threshold. The [stage readings](stage.csv) leave the identity of the delivered spin unresolved.

## Where calibration fails

Let $x$ and $y$ be the probabilities of presenting the spare on undamaged and damaged specimens respectively. With W on separate controls the singlet probability is $C=1-3x/4$. Assuming the same substitution probability on damage predicts $3(1-C)/20$ wrong labels per admitted damaged specimen. The actual rate for the reader alone is $F=9y/80$.

The [transfer test](graded_transfer.csv) failed in four of six settings for the equal-rate assumption. At $x=1/4$ the undamaged calibration always read 13/16. Holding that reading fixed, the wrong-label probability was zero for a protected damaged path, 9/320 when $y=1/4$, and 9/80 when $y=1$. A perfect undamaged control also allowed 9/80 wrong labels when the switch substituted a spare only after damage.

## Estimating risk without seeing the true history

The reader uses two representative samples from the same population. Measure W alone on one, and record labels alone on the other. A reporting switch retains a common fraction $g$ of each conclusive label. A lost label looks like an abstention. Let $d$ be the fraction damaged and $z=dy$ the fraction both damaged and substituted.

The available data are the control rate $C$, the mixed population's W rate $w$, the reported call rate $T$ and the reported D rate $H$. All are per admitted specimen in the appropriate sample. For $C>1/4$ and $T>0$ the [inference function](score.py) uses

$$d=\frac{C-w}{C-1/4},\qquad z=\frac{12(dT-H)}{3T+15H},\qquad g=\frac{160T}{12+15z}.$$

The estimated wrong-label probability per admission is $9gz/80$. Dividing by $T$ gives the error fraction among reported calls. The calculation identifies an aggregate risk. It cannot point to the wrong individual calls.

| Population | Control C | Mixed W rate | True wrong per admission | Inferred wrong per admission |
|---|---:|---:|---:|---:|
| Clear | 13/16 | 5/8 | 0 | 0 |
| Masked | 13/16 | 17/32 | 3/140 | 3/140 |
| Flat control, clear | 1/4 | 1/4 | 0 | Undetermined |
| Flat control, masked | 1/4 | 1/4 | 3/140 | Undetermined |

Each row reports I, S and D with probability 1/40 apiece and abstains with probability 37/40. The [full results](inference.csv) include a fifth population with unequal label frequencies. Its inferred risk was 27/800 per admission, or 18/47 among calls. The inversion assumes stable calibration, an unchanged reference and equal retention across labels. It makes no finite-sample precision claim near the flat control.

**Per issued launch** in the masked population, 11/16 are rejected by B's filter, 37/128 are admitted with no reported call, 15/896 give a correct label and 3/448 give a wrong one. The last two sum to 3/128. These are model probabilities at full load.

## The probe changes the record

Measuring W first and pooling both outcomes gives an equal mixture of the original state and the state with the socket and R exchanged. On damaged specimens the exchanged part alone gives a wrong label with probability 3/40. This changes the pooled probability to $(6+9y)/160$. It raises the error rate for $y<2/3$, leaves it unchanged at $2/3$ and lowers it above that point. Measuring W last preserves the already recorded labels.

Returning the clock to its original symmetric spin sector requires reversing the actual route in a separate audit. The classifier cannot use that route. The return test checks one sector of the physical state. It gives no guarantee that all correlations survive.

| Operation on admitted D | Return with real memory | Return with spare |
|---|---:|---:|
| W alone | 13/16 | 1 |
| Reader alone | 79/80 | 0.937295 |
| W first, then reader | 0.799219 | 0.961021 |
| Reader first, then W | 0.783389 | 0.937295 |

Both W-first return rates and the W-last return with real memory were exploratory. The [raw branches](branches.csv) and [independent exact values](exact.csv) include all outcomes. Undoing the coherent writes before keeping a result restores the modeled input and leaves no verdict.

With both readings, a full-load launch reserves 30 operation tokens, spends 293/16 on average and leaves 187/16. Retention consumes one blank bit and one blank four-symbol cell per admission, including abstentions. The [ledger](issued.csv) tracks both routes. The cost model assigns tokens and omits physical gate construction, resetting the reservoirs, erasure and the cost of suppressing reports.

## Scope and verification

The independent counters report 1 and 2 in supplied reaction units. This simulation uses local exchanges and their dependencies, with no common tick, velocity or elapsed-time input. It assumes spin in units of ℏ, quantum probabilities, an ideal reference pair, specified readout operations, a rigid axis and a reference pitch. It establishes a limit on interpreting clock records. A common interval and a length scale remain open.

The [protocol](protocol.md), [single-path predictions](forecast.csv), [transfer cases](transfer.csv) and [blind populations](cohorts.csv) preceded evaluation. The first input normalization check stopped at trace 5 because the amplitude lacked a factor of $1/\sqrt{5}$. The correction preceded every scored table and changed no forecast. The [matrix calculation](apparatus.py) matched all 105 nonblank single-path forecasts. A [separate exact calculation](audit.py) reproduced 132 branch probabilities and their joint return probabilities within 1e−10.

[Lean](Transfer.lean) proves the calibration condition, pooled measurement identity, error limits and crossover given the supplied responses. [Z3](support.smt2) checks the conditional bounds, uniqueness away from the flat control and an explicit ambiguity at that control. These checks assume the spin response laws. No empirical data entered.

Extract the [study ZIP](../../archives/LAW-0044.zip) and run `sh replay.sh` with the [listed tools](environment.txt). [History](HISTORY.md) · [Replay log](replay.log) · [Discussion](https://github.com/prabhatg/no-time-physics/issues/131).
