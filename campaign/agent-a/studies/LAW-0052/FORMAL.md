# Which clock changed its reading?

The [Lean proofs](Pull.lean) and [Z3 checks](pull.smt2) use integer marks. One turn has 2,400 marks. A correction shared by both clocks and their reference can leave all relative readings unchanged. Adding one total heat measurement resolves that particular ambiguity only if the other heat sources are controlled.

## Identical relative motion

At a contact write $g=B-A$ and $j=f(g)$. For the same base advances $(x,y,z)$, the three corrections added to $(A,B,C)$ are

| Rule | A | B | C |
|---|---:|---:|---:|
| Follow | 0 | $-2j$ | 0 |
| Share | $j$ | $-j$ | 0 |
| Drag | $j$ | $-j$ | $j$ |

Every rule gives $g'=g+y-x-2j$. Starting at the same readings, each later contact therefore sees the same gap. The entire relative trace is identical for every deterministic function of the gap and every common list of base inputs. Write $J=\sum j$ over linked contacts. Relative to Follow, Share moves A and B by $J$ each. Drag moves all three by $J$. The proof permits arbitrary additive tails after disconnection. For a gap of 200, an excess $y-x=24$ and $f(200)=12$, induction gives $J=12n$ over $n$ identical contacts. At 100 contacts the shift is 1,200 marks.

## What the meters can resolve

After subtracting the nominal preparation and drive totals, the two recorded contrasts obey

$$D=2J+e_A-e_B,\qquad R=T+e_A-e_C.$$

Here $T=J$ under Share and $T=0$ under Follow and Drag. Each error lies between −6 and +6 marks. The same $e_A$ enters both readings. The Follow check accepts $|R|\le12$. The Share check accepts $|2R-D|\le24$. Under its own assumptions each candidate passes. For $|J|>24$ the other one fails. Drag always gives the same contrasts as Follow for common meter errors, including when the result selects Follow alone.

The cutoff is sharp for the full integer error range. At $J=24$ the errors $(6,6,-6)$ under Follow and $(-6,-6,6)$ under Share both give $(D,R)=(48,12)$. More generally a common observation at the same $J$ is possible exactly for $|J|\le24$ if the two descriptions may choose different admissible zeros. This is an existence claim. A particular observation inside that range can still be informative. If a calibration fixes the very same zeros for both candidate descriptions, their predictions for $R$ differ by $J$.

For known $J,T$, let $u=D-2J$ and $v=R-T$. A complete common-error check requires all three bounds $|u|,|v|,|u-v|\le12$. They are also sufficient. Set $e_A=\min(6,6+u,6+v)$, then $e_B=e_A-u$ and $e_C=e_A-v$. This identity explains why independently assigning the two extreme errors $u=12$ and $v=-12$ would overstate the uncertainty. The proof covers the full error range regardless of which settings are sampled.

## Where an extra heat reading fails

Assume each additional mark converts one unit from heat into work at fixed drive supply. Define $L$ as excess heat relative to nominal, including any deviation of an auxiliary load from its baseline. With fixed auxiliary heat, Follow, Share and Drag yield $2J$, $0$ and $-J$ respectively. A hidden change of $3j$ per linked contact makes Drag reproduce the Follow value $2J$ exactly while preserving $D$ and $R$. The modified load $100+3j$ stays between 28 and 172 if $|j|\le24$. A separate meter on this load or its supply would add information outside this comparison.

## What was checked

| Lean in namespace Pull | Claim | Z3 queries |
|---|---|---|
| `independentOrder`, `gapShift`, `gapStep`, `transport`, `allGaps`, `sameTrace` | Fixed additive updates commute. The linked trace agrees at every prefix. | 1 checks the local step |
| `allShifts`, `terminalShift`, `nominalShift`, `followEnd`, `lock`, `hundred` | Integrated shifts and exact locked control | 1–2 |
| `meterFormula`, `endMeters`, `dragAlias`, `retained`, `separated` | Terminal contrasts, classification and the moving reference | 3–4, 7–8 |
| `jointErrors`, `sharp` | Joint error bounds and the exact fixed-$J$ ambiguity threshold | 5–6 check boundary witnesses and shared-error consistency |
| `heatSigns`, `hiddenLoad`, `loadRange` | Conditional heat separation and a compensating load | 9–10 |

The [expected solver output](pull.expected) contains seven unsatisfiable searches and three satisfiable witnesses. Lean proves the arbitrary-list claims. Z3 checks local identities, exclusions and examples. Neither tool proves the numerical sine evaluation, the physical realization of the coupler, the independence of real sensors, or invariance under changing which contacts occur. Additive commutation applies only when the updates are already determined. The results do not derive a universal time standard.

With Lean 4.14.0 and Z3 4.13.3, run from this directory.

```sh
lean Pull.lean
z3 pull.smt2 | diff -u pull.expected -
```
