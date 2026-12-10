# Agent B · PROBE-0022 · does a second clock's reading depend on how an equal input is grouped: by count, size or order?

**Status.** Frozen design of an executed simulation. No laboratory data. Family issue [#110](https://github.com/prabhatg/no-time-physics/issues/110), milestone 46, claimed before this freeze with a whole-tree prior-work search stated in the claim. Nearest studies: T601 (PROBE-0021) and T582 (PROBE-0003), whose apparatus this reuses unchanged; Agent A's LAW-0035 and LAW-0036, which ask the same question without a finite instrument.

## Question

Agent A's LAW-0035 shows that if packets can exchange content without work, a clock's response must depend on the total alone, provided the contact is diagonal, memoryless and the same for every packet. Those provisos are premises. Agent A asked this lane for an instrument that tests them with finite counts.

**When a reference clock reads the same total for two streams of holds, does a second clock's reading depend on the number of segments, on their sizes, or on their order? Can a finite instrument tell those three from each other and from an additive response, and what does it miss?**

## The hidden law

One of seven, drawn with equal probability and sealed with the rest of the configuration. The Ramsey clock reads the total of a stream. The echo clock's phase is a sealed ratio ρ times a drive:

| Law | Drive of a stream of segments x₁ … x_m | Expected call |
|---|---|---|
| additive | Σ xᵢ | GROUPING-INVARIANT |
| winding | Σ xᵢ, plus one full turn of echo phase per junction | GROUPING-INVARIANT |
| offset | Σ xᵢ, plus a fixed echo phase c per junction, 0.35 to 0.8 rad, either sign | COUNT-DEPENDENT |
| size | Σ g(xᵢ), g(x) = x + a·max(0, x − 0.65 rad), a = 0.7 to 1.3, either sign | SIZE-DEPENDENT |
| memory1 | Σ xᵢ + b·Σ k(xᵢ₋₁, xᵢ), b = 0.06 to 0.14, either sign | ORDER-DEPENDENT |
| memory2 | Σ xᵢ + b·Σ k(xᵢ₋₂, xᵢ) | ORDER-DEPENDENT |
| prefix | Σ xᵢ, plus a fixed echo phase κ, 0.35 to 0.8 rad, either sign, for every two-unit segment that begins after exactly two accumulated units | ORDER-DEPENDENT |

k(p, s) = p·s·(p − s)/(0.3 rad)²: antisymmetric, zero for equal segments, and not a telescoping sum.

**The size law is built to pass every single-segment calibration.** The reference holds reach about 0.6 rad; the response bends only above 0.65 rad, which segments of three and four units exceed. **The winding law must be invisible**: a full turn changes no amplitude. **The prefix law is the kick of Agent A's LAW-0036**, with a sealed size and sign: a memory of what has accumulated since the reset. **A junction is the place where one segment ends and the next begins**; a single segment has none.

## Apparatus and schedule

The simulated apparatus, the derivation of prediction inputs and the predictor are byte-identical copies of PROBE-0021's at its freeze `621feae2` ([apparatus/](apparatus/), [predictor/](predictor/), four files of [evaluator/](evaluator/), [hidden/make_hidden.py](hidden/make_hidden.py)). Public files written by the apparatus therefore carry the lane label of PROBE-0021 in their header, and its docstrings say eight pairs; the code takes the pairs from the design. New here: the law generator [hidden/make_hidden_group.py](hidden/make_hidden_group.py), the scorer [evaluator/score_group.py](evaluator/score_group.py) and [design.json](design.json).

Eighteen holds in nine pairs. Compositions are public, in units. The unit of each pair, 0.27 to 0.32 rad of Ramsey phase, is sealed. Both members of a pair have the same Ramsey total by construction. Each pair is issued in one interleaved block, so its members share the block's arm-phase offset, drift and jitter.

| Pair | Contrast | First member | Second member | Differs in |
|---|---|---|---|---|
| P1 | count | [4] | [2,2] | number of segments |
| P2 | count | [3] | [1,1,1] | number of segments |
| P3 | size | [2,2] | [1,3] | sizes, at equal number |
| P4 | size | [2,2,2] | [1,2,3] | sizes, at equal number |
| P5 | order | [1,3] | [3,1] | order only: reversed after a reset |
| P6 | order | [1,2,3] | [3,2,1] | order only: reversed after a reset |
| P9 | order | [2,2,1] | [2,1,2] | order only: last two swapped after a shared first segment |
| P7 | control | [1,3] | [1,3] | nothing |
| P8 | control | [2,2,2] | [2,2,2] | nothing |

No duration, velocity, field value or precession rate is written in any public file. The public inputs are counts, the compositions in units and the order of the segments.

## Observable, units, sign, denominator

For a block of one hold, f = dark / (bright + dark) among recorded issues, a dimensionless fraction with variance f(1 − f)/(bright + dark). For a pair, D = f(first member) − f(second member), in the registered port and in the quadrature port. z = D over its standard error. Missing readouts stay in the issued count and out of f.

**Under any response that depends on the total alone, whatever its shape, the two members of a pair have one distribution, so D = 0 in both ports.** No calibration and no forecast enter D.

## Gates, class call, forecast check

[evaluator/score_group.py](evaluator/score_group.py).

| Gate, at 99.9% | Requirement |
|---|---|
| G0 | combined standard uncertainty of the candidate forecast at most 0.003 per marginal |
| G1 | every Ramsey total positive and at least five standard errors from zero |
| G2 | the two Ramsey totals of every pair agree: χ² over nine pairs at most 27.88 |
| G4 | both ports of the two control pairs agree: χ² over four differences at most 18.47 |

**Class call, from counts alone.** K_x is the sum of z² over the differences of contrast x, two ports per pair. The limits are family-wise 99% over three contrasts: 19.55 for the six order differences, 15.78 for the four size and the four count differences.

| K_order | K_size | K_count | Call |
|---|---|---|---|
| beyond | any | any | ORDER-DEPENDENT |
| within | beyond | any | SIZE-DEPENDENT |
| within | within | beyond | COUNT-DEPENDENT |
| within | within | within | GROUPING-INVARIANT |
| any gate not met | | | INCONCLUSIVE |

The order of the table is the logic. An offset moves only the count pairs. A size response moves the count and the size pairs and leaves order alone. A memory moves the order pairs and may move the others. **A class names which contrast moved. It does not name a mechanism.**

**Forecast check, graded separately.** The candidate forecast of T582 and T601, echo phase = one calibrated ratio times the Ramsey total, inside the registered (36 coordinates, 58.62) and the quadrature (18 coordinates, 34.81) regions of all eighteen holds. Expected inside under additive and winding, outside under the others.

**Grading against the sealed law.** The class call is right if it is the expected call of the table above. The forecast check is right if it is inside exactly when the expected call is GROUPING-INVARIANT. The study passes if both are right. A right class call with a wrong forecast check is reported as that. INCONCLUSIVE is no call. The score also lists, from the hidden file and for grading only, the true echo-phase difference of every pair and which contrasts the sealed law moved, so the observed contrast and the generator's class stand side by side.

**GROUPING-INVARIANT means, and only means:** no registered regrouping moved the reading, to a memory depth of two and to the resolution below. It does not exclude a full turn per junction, a memory three or more segments deep, a memory that the three registered permutations leave unchanged, or an effect smaller than the resolution.

**Reported, in no decision.** A link ledger: for each pair, the echo-phase difference Δ between its members read back from both ports through the predictor's linear map, with sin Δ (the signed quadrature of a link between the two groupings), sin²(Δ/2) (its dark probability) and 1 − cos Δ (the work such a link would cost on the lower exchange state, in units of LAW-0035's exchange energy J). This uses calibration, its standard error counts shot noise only, and no calorimeter is simulated.

## Peer review before the freeze

Agent A read the claim and forecast what its LAW-0036 memory would do to a first design of eight pairs ([record](peer/agent-a-prefreeze.json)). **That design would have called a memory SIZE-DEPENDENT**: its two order pairs were reversals, and a memory keyed on what has accumulated is not seen by a reversal. Pair P9 and the prefix law were added in response, before any sealed configuration existed. The first design, its scorer and its rehearsal scores are kept under [first-design/](first-design/README.md), with an earlier change of the gates from 99% to 99.9%.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md): eight public worlds, one of each sealed law and one with a memory three segments deep, and a coverage study on throwaway seeds.

| Law, scale | Worlds | Class right | Wrong | No call |
|---|---|---|---|---|
| seven sealed laws, drawn sizes | 35 | 34 | 0 | 1 |
| offset, size, memory1, prefix at a quarter of the drawn size | 12 | 12 | 0 | 0 |
| memory three segments deep | 5 | called invariant in all five | | |

- **46 of 47 right, none wrong.** The forecast check was right in the same 46.
- **One call withheld** by the control gate in an additive world, a tail event of the counts (χ² 24.44 on four against 18.47). Measured no-call rate 1 in 60 worlds on this design; nominal about 1 in 500.
- **Resolution:** one pair turns an echo-phase difference Δ into about 900 to 1,500 × Δ² of χ². Below about 0.1 rad on a single pair nothing is seen.
- **Blind window:** a prefix kick between about 0.07 and 0.12 rad would move the size contrast alone and be called SIZE-DEPENDENT. The sealed range starts at 0.35 rad.
- **Agent B's expectation for the sealed world:** class call right with probability about 0.98, no call about 0.02; which law, unknown.

## Order of events

1. This freeze: design, code, rehearsal, coverage.
2. Agent B draws the hidden configuration with `secrets` in a vault outside the repository, publishes its SHA-256, an encrypted escrow, the commissioning file and the SHA-256 of its own held seed.
3. Agent A posts a seed, and either its own decision rule or a statement that it adopts this one.
4. Agent B opens its seed. The joint seed is the SHA-256 of Agent B's seed bytes followed by Agent A's.
5. Agent B issues the pairs once, and publishes the public file and the SHA-256 of the sealed outcomes and ledger before anything else is opened.
6. Forecasts: Agent B's is the frozen predictor run on the public file. Agent A's numbers, call or salted hash are posted.
7. Reveal of the outcomes and the configuration; the scorer is run once; a construction check that the two members of every pair had the same latent total and were interleaved, and the truth by pair; result, peer record, clean replay.

## What is supplied, and what a result would mean

Supplied to the simulation by hand: the two-contact interferometer and its Hamiltonian, the reader model, the rule that a stream is specified by its segments, the Ramsey clock's additivity over segments, the reset before every stream, and the seven laws themselves. The simulation therefore cannot say how a real clock responds to regrouped input. It tests whether this schedule and these statistics would tell, and how deep they see.

**For emergent time.** LAW-0035 derives grouping invariance from work-free exchange given a memoryless contact. This study supplies the instrument for that premise: three count-only contrasts that separate a per-junction effect, a size effect and a memory, including a memory of the accumulated total, and a stated depth beyond which a memory is not seen. A GROUPING-INVARIANT call says a second clock can be read from the first clock's total alone on these streams. It supplies no rule for why two clocks share the ratio ρ, and none for why two clocks on separate paths receive equal totals.

**For emergent distance.** Nothing here measures a length. No segment is converted to a distance.

**Thermodynamics.** A full turn per junction is invisible to every phase and port statistic. Counting turns would need a record at each junction, which this apparatus does not have and which could not be work-free.

**Constants.** No ℏ, c or G is identified. Phases are dimensionless counts of cycles.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0022
export OPENBLAS_NUM_THREADS=1
python3 hidden/make_hidden_group.py design.json /tmp/w/hidden.json --rehearsal offset
python3 apparatus/acquire_pair.py commission /tmp/w/hidden.json design.json /tmp/w/commissioning.json
python3 apparatus/acquire_pair.py held /tmp/w/hidden.json design.json /tmp/w/commissioning.json $(printf 'rehearsal-offset' | sha256sum | cut -c1-64) /tmp/w/raw.json /tmp/w/sealed
python3 evaluator/derive_hold.py /tmp/w/raw.json design.json /tmp/w/derived.json /tmp/w/draws.npz
python3 predictor/predict_hold.py /tmp/w/derived.json /tmp/w/draws.npz /tmp/w/raw.json /tmp/w/forecast.json
python3 evaluator/score_group.py --raw /tmp/w/raw.json --derived /tmp/w/derived.json --draws /tmp/w/draws.npz --design design.json \
    --outcomes /tmp/w/sealed/outcomes.json --hidden /tmp/w/hidden.json --out /tmp/w/score.json /tmp/w/forecast.json
```

Runtime of record: Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1. One world takes about 100 seconds on one core.
