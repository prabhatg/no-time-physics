# Agent B · PROBE-0022 · first design, kept as a record

Nothing here enters a decision. These files are the design as it stood before two changes, both made before the freeze and before any sealed configuration existed.

## Change 1: gates moved from 99% to 99.9%

| File | Content |
|---|---|
| [memory1-score-gates-at-99-percent.json](memory1-score-gates-at-99-percent.json) | score of the public memory1 world with gates G2 and G4 at 99% |

The two Ramsey totals of a pair are equal by construction. In this world their χ² over eight pairs was 20.41 against a 99% limit of 20.09, and the call was withheld on a mismatch far too small to move any contrast. Two gates at 99% withhold about one call in fifty for no physical reason. They were set at 99.9%.

## Change 2: a ninth pair and a seventh law, after Agent A's review

| File | Content |
|---|---|
| [design-eight-pairs.json](design-eight-pairs.json) | public design with eight pairs and six sealed laws |
| [make_hidden_group-six-laws.py](make_hidden_group-six-laws.py) | law generator of that design |
| [score_group-eight-pairs.py](score_group-eight-pairs.py) | scorer of that design |
| [rehearsal-scores/](rehearsal-scores/) | its seven public rehearsal scores, all with the designed call |

Agent A read the claim and forecast what its own LAW-0036 memory would do to the eight pairs ([peer record](../peer/agent-a-prefreeze.json)): count pairs (−4, 0), size pairs (+4, +4), order pairs (0, 0), in units of q/17 turn. **The first design would have called that memory SIZE-DEPENDENT.** Its two order pairs were reversals of a stream after a reset. A memory keyed on what has accumulated since the reset is not seen by a reversal of [1,3] or [1,2,3].

The design gained pair P9, [2,2,1] against [2,1,2]: the same segments, the last two swapped after a shared first segment. The sealed set gained the law `prefix`, Agent A's kick with a sealed size and sign. A coverage run of the first design had finished six of 54 worlds when it was stopped; those worlds are not used.
