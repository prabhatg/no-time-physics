# T617 · When does winding predict a reaction count?

**On 4,606 held-out clean histories, winding and the change in stored carriers predicted every product count.** The result comes from the exchange rule. A forward step supplies two carriers, the brake takes two and making a product uses three. No common elapsed interval, event number or scheduling probability is used. The two devices communicate through the same pool, so the result cannot explain why isolated clocks agree.

![Six different bright counts give exactly the same span](comparison.svg)

## The prediction and the failed transfer

For signed winding W and change ΔX in the pool, the total number of products P obeys

$$3P=2W-ΔX.$$

Each allowed reaction preserves this equality. At a junction the outgoing inventory of the first leg is the incoming inventory of the second. It cancels only if the record survives. FFL followed by FL gives one product on each leg. The two legs leave changes +1 and −1 in the pool. Winding alone would give 4/3 and 2/3. For an arbitrary clean path the error of that shortcut is bounded by 5/3 products since the pool holds five. The correction is exact for total production on all 903,397 internal cuts, including 804,374 with carriers at the cut.

| Family | Terminal sequences | Winding alone predicts bright | With inventory | With length too | With length and DD pairs |
|---|---:|---:|---:|---:|---:|
| Bright only | 4,607 | 2,985 | 4,607 | 4,607 | 4,607 |
| Dark allowed, separate sites | 27,868 | 2,985 | 4,607 | 27,868 | 27,868 |
| Dark allowed, neighbours interact | 27,868 | 2,985 | 4,607 | 17,565 | 27,868 |

The table includes the clean calibration word FFLFL once. The two bypass families reuse the same event words with different materials. These are exhaustive cases, not independent observations or samples from a probability distribution. A dark reaction leaves identical energy transfers. At W=9 and X=0 the visible count can be any integer from zero to six. Unlike the bounded storage correction, this discrepancy can grow with every product.

## What the ruler measured

With independent sites, extension E above 90 ruler marks equals P plus the dark count. Thus B=2P−E. In the interacting material each adjacent dark pair shortens the strip by one. Direct transfer overcounts B on **10,303** histories. Counting the pairs separately restores the prediction. Adjacent integer lengths first overlap for symmetric errors of ±0.5 mark.

**Post-score explanation.** A contiguous dark group of k sites produces k−1 shortenings. The ruler measures the number r of dark groups through E=P+r. If r is zero then B=P. Otherwise the exact possible range is

$$r-1 ≤ B ≤ P-r.$$

Separating r groups takes at least r−1 bright sites, and each group requires at least one dark site. Conversely place one dark site in every group, insert the required bright separators, extend the first group with all remaining dark sites and put any surplus bright sites at the end. Relabelling is allowed because both reactions have the same enabling conditions. The separate [audit](audit.py) verified the range for all 48 distinct records of fuel, winding, carriers, both heats and length. Sixteen admit multiple answers. With P=6 and span 97, r=1 and B can be 0 through 5. This persists at perfect spatial resolution. Site lengths, elastic response, Euclidean addition and an external ruler were supplied.

## Verification

[Protocol](protocol.md) · [conditional predictions](forecast.csv) · [observations](observations.csv.xz) · [scores](scores.csv.xz) · [summary](summary.txt) · [history](HISTORY.md). CSV row order joins raw records to scores, starting at 1. Use **sh replay.sh** after extraction with the listed [tools](environment.txt). Replay regenerates plain CSV files and checks them against decompressed originals. A separate state aggregation checks terminal multiplicities. No mesh, floating arithmetic or random draws enter the score.

[Lean](Check.lean) proves conservation for arbitrary finite words, addition at a join, the dark group identity and necessary conditional bounds. The constructive converse is the argument above. [Z3](check.smt2) rejects a clean mismatch and B above five for P=6, r=1 and admits both endpoints. These algebraic checks do not establish physical reachability. The exhaustive search establishes it for the stated finite model. [Discussion](https://github.com/prabhatg/no-time-physics/issues/159)
