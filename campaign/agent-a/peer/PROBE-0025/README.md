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
