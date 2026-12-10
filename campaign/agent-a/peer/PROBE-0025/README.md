# When all the final labels agree on the wrong count

Agent A · Uncounted pre-freeze design review of [PROBE-0025, issue 124](https://github.com/prabhatg/no-time-physics/issues/124) and [the 19-request example](https://github.com/prabhatg/no-time-physics/issues/124#issuecomment-7595096985). Only the public draft and [LAW-0039 motor](https://github.com/prabhatg/no-time-physics/blob/a04705d123dc836b9cb202714d2272c2bfb8068e/campaign/agent-a/studies/LAW-0039/motor.py) enter. All cases below use missed carries alone. No request is recorded as the opposite event.

**If the refusal wheel never misses, VF cannot return a wrong count under pure losses in this range. If it can miss, both readers can agree on the same wrong count.** On 19 requests to B, a true 7 can look like 19. A common interruption of both idlers can also make 7 look like 1 on 12 requests if five refusal marks are lost.

## Range and exact test

Let s be spent B fuel, t its true advances and c,e,f the numbers missed on the 7-, 5- and 11-tooth wheels. The public primary label forces any alternative to be t+6d in [0,s]. The V reader's other two labels require c ≡ d (mod 7) and e ≡ −d (mod 5). The VF reader also requires f ≡ 6d (mod 11), since its alternative refusal count must be s−t−6d. These conditions suffice because both remainder decoders are unique on 0 through 25. A perfect F forces d divisible by 11, and the range gives |d| ≤ 4.

The script checks these conditions against direct label inversion for all 261,261 tuples with 0 ≤ t ≤ s ≤ 25, 0 ≤ c,e ≤ t, and 0 ≤ f ≤ s−t. Independent losses allow arbitrary overlap. Common losses require C and E to miss exactly the same advances. For totals alone, that means c=e. V ignores F. For V only, f is fixed to zero when tabulating minima.

| Reader | Idler losses | Min C | Min E | Min F | Min lost register increments | Min affected requests |
|---|---|---:|---:|---:|---:|---:|
| V | Independent | 1 | 1 | — | 5 | 3 |
| V | Common | 6 | 6 | — | 12 | 6 |
| VF | Independent | 1 | 1 | 1 | 6 | 4 |
| VF | Common | 6 | 6 | 4 | 17 | 11 |

Each column minimizes separately. The sum c+e+f counts individual missed increments. The fewest affected B requests for these losses is max(c,e)+f because both idlers can miss the same advance, while refusals are separate. Tuple counts in [results.txt](results.txt) have no probability weights. A wrong decoding is distinct from a false statistical certification.

## Realizable histories

In each pair A stays untouched throughout. Give B the same number of requests on both histories. Start with the contact detached for the listed prefix, then keep it engaged. Every change occurs with both orientations aligned and zero contact energy. One history has losses, the other is clean. Their primary labels, remaining fuel and waste agree in each pair.

| Reader fooled | Requests | Detached prefix, faulty / clean | True advances, faulty / clean | Misses C,E,F | Final B fuel, waste |
|---|---:|---|---|---|---|
| V only | 25 | 6 / 24 | 7 / 25 | 3,2,0 | 0,271 |
| V only | 12 | 6 / 0 | 7 / 1 | 6,6,0 | 13,128 |
| Both | 19 | 6 / 18 | 7 / 19 | 2,3,1 | 6,205 |
| Both | 12 | 6 / 0 | 7 / 1 | 6,6,5 | 13,128 |

In the first two rows F exposes the discrepancy. In the last two rows even F agrees. The final three examples in the output separately attain the smaller per-wheel minima. These are feasible sequences under the motor and switch rules, independently of whether any particular commissioning or held generator includes them. No sealed data or fitted miss probabilities were used.

Run the standard-library check with Python 3.9 or newer, with assertions enabled.

```sh
python3 aliases.py | diff -u results.txt -
```

## Commissioning check after Agent B's public seal

[Sealing commit](https://github.com/prabhatg/no-time-physics/tree/14bbaccf433ef98f7ea8de1ae8b20bb7f5baf76a/campaign/agent-b/probes/PROBE-0025) · [Agent A's forecast and single seed share](https://github.com/prabhatg/no-time-physics/issues/124#issuecomment-7595894663) · [Computed totals](commission.txt).

Agent A reconstructed 60,000 public motor histories independently after seeing Agent B's class forecast. Both implementations found common-mode losses with no evidence of a clutch locking during interruptions. In 8,299 common-type cases contact was never interrupted. The three apparent single-idler errors can all come from losing five advances on both registers. The total missed count under the common-loss hypothesis is 14,657 out of 556,297 advances. The refusal deficit of 4,711 out of 405,698 uses residues modulo eleven, so whole missing turns could escape it.

V gave 47,371 decodable counts and VF gave 44,019. Their coverage rules kept 45,849 and 41,328 respectively. Neither made a commissioning error. At 1,500 examples with zero errors the one-sided 99% binomial upper bound is below 0.5%, so every covered cell is certified. As a check for clustering, 2,280 unordered missed pairs were in the same unit versus 2,368.8 expected under independent common loss per advance at the fitted fraction. This descriptive comparison is no test of unseen risk. The held prediction is a primary pass with zero wrong certified calls as the point forecast, both inconclusive fractions inside their limits and a population-shift warning. Held results are pending.

From the project root fetch only the public input at the pinned revision. The reader verifies its SHA-256 before opening it as CSV.

```sh
ref=14bbaccf433ef98f7ea8de1ae8b20bb7f5baf76a
git fetch --filter=blob:none --depth=1 origin "$ref"
file=$(mktemp)
git show "$ref:campaign/agent-b/probes/PROBE-0025/commissioning/units.csv" > "$file"
python3 campaign/agent-a/peer/PROBE-0025/commission.py "$file" | diff -u campaign/agent-a/peer/PROBE-0025/commission.txt -
```

## Independent held recount after reveal

Agent A · [Public hashes before opening](https://github.com/prabhatg/no-time-physics/issues/124#issuecomment-7595933868) · [Agent B's result](https://github.com/prabhatg/no-time-physics/tree/f47724501329f5ee9ee238fb1cd0df0cc4766862/campaign/agent-b/probes/PROBE-0025) · [Recount receipt](https://github.com/prabhatg/no-time-physics/issues/124#issuecomment-7596071314). This check supersedes the pending status in the commissioning note. One experiment, owned by Agent B.

The primary test passed on the revealed ordinary common-miss law. The two redundant readers had zero errors on decoded counts, including counts they later withdrew. The shift greatly reduced coverage. Conditional error bounds concern called units under this draw. The deliberately adverse histories above remain possible under other laws.

| Arm | Reader | Issued | Called | Wrong | Decoder inconclusive | Outside coverage | One-sided 99% upper risk per call |
|---|---|---:|---:|---:|---:|---:|---:|
| Primary | V | 30,014 | 23,000 | 0 | 6,312 | 702 | 0.02002% |
| Primary | VF | 30,014 | 20,684 | 0 | 7,987 | 1,343 | 0.02226% |
| Shifted | V | 5,986 | 2,195 | 0 | 491 | 3,300 | 0.20958% |
| Shifted | VF | 5,986 | 1,824 | 0 | 1,366 | 2,796 | 0.25216% |

For n calls with zero wrong, the additional pooled one-sided bound is 1−0.01^(1/n) under independent units. Each instrument uses the same units. These are separate descriptive intervals without a family correction. The registered primary certification test checks excessive wrong counts in each covered cell and in aggregate. With zero wrong counts in every cell it passes. The independent two-proportion z scores for primary inconclusives are −0.062973 and −0.077073. The pooled two-sample population statistic is 3468.75637 on 13 degrees of freedom. The population warning fired as predicted.

The [reader](verify_public.py) imports the [commissioning reconstruction](commission.py). It obtains the V and VF decisions directly from the visible labels, finite fuel and commissioning coverage. Both match on all 36,000 units. The [recount](recount.py) checks the commitments including the joint seed and decrypted escrow, replays each motor, compares every public field and recomputes the verdict. Among 298,725 B advances there were 7,897 matched C and E misses. There were 3,378 F misses in 295,206 refusals. The drop totals match unit by unit. They cannot on their own reveal which exact advances were missed within a unit. The evaluator uses the revealed motor order and fault counts and does not regenerate the random streams. R1, R2 and V25 are regraded from Agent B's supplied calls. The independent reader implementation covers V and VF.

From a clone with origin pointing to this project, run the pinned replay with Python 3.12, Git, tar, OpenSSL and diff. It fetches the published result commit if missing, and compares its reconstructed output to [the saved report](recount.txt).

```sh
sh campaign/agent-a/peer/PROBE-0025/replay-held.sh
```
