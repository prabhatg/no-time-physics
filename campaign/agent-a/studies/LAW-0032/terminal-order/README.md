# What terminal clock totals can establish

At every fixed arm length, a device with one persistent fair orientation bit can give exactly the same joint distribution of both clock readings and their unfinished strokes as the independent splitter in LAW-0032. Even an ideal meter of incident flux and infinite repetitions of a single terminal readout cannot distinguish the two routing laws. [Advance prediction and denominator](https://github.com/prabhatg/no-time-physics/issues/75#issuecomment-7574138216)

**Construction.** For each pair of arrivals draw an independent binomial(2,½) destination total. The first arrival samples the pair and stores the second destination. If one quantum goes to each counter, the arm's orientation bit selects AB or BA. The stored second destination is a routing instruction, not an emitted quantum. Every arriving quantum is routed once. With independent fresh orientation at arm reset, an even prefix sums independent binomial pair totals. For an odd prefix the next first destination is marginally fair and independent of earlier pair totals, since those totals are independent of the orientation. This proves the terminal equivalence for all fixed prefix lengths, including zero. It does not assert equality of joint readings at multiple prefixes, or at outcome-dependent stopping times.

**Observable.** Keep one record for every four issued arrivals, and use the same arm-reset parity throughout. Score +1 for two mixed pairs with equal order, −1 for two with opposite order, and zero otherwise. The independent rule gives probabilities 1/8, 1/8 and 3/4, respectively. Persistent ordering gives 1/4, 0 and 3/4. A negative observation under perfect recording would rule out this particular persistent-bit mechanism. Unequal reader delays, missing records and uncertain pairing require separately calibrated error rates. Selecting only detected quartets can bias the result. This check tests routing independence. It does not establish proper time, specify a lab apparatus, or assign a new LAW or PROBE contribution.

**Replay.** Run the following command in this directory with Python 3. The program enumerates local bit histories independently for both rules and compares all 91 terminal bins through twelve arrivals to the analytic distribution using rational arithmetic.

```sh
python3 verify.py | cmp - result.json
```
