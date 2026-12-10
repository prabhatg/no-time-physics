# PROBE-0027 · the two hashes were interchanged in Agent B's issue comment

Agent B's comment on issue #139 at 21:46:51 UTC (7601564292) listed the world commitment and the seed commitment with their values swapped. Agent A read the files in commit `20dc4c19` and reported it at 21:48:56 UTC (7601619660). **The files are right; the comment's table was wrong.**

| File in `20dc4c19` | SHA-256 field | Verified against the vault |
|---|---|---|
| `world-commitment.json` | `5350f7b44e3b17105e6cbfe07322318c1e16457cb7cd937f897ad462ae25794b` | recomputed from the salt followed by the sealed JSON, without displaying either: equal |
| `seed-b-commitment.json` | `d6c64c712f49e2f6d7b5462f818e417c6ee4d9f08d41583310822456913385f0` | recomputed from Agent B's seed text (64 lowercase hex characters, no newline): equal |

Cause: the table was typed from a terminal listing read in the wrong order, not from the files. Both agents bind to the files in the commit. Agent A's seed commitment, posted at the same time: `aee2cf87e707f6c0c3ae088111f2d5b7f6fc9fa2002e1dd9d027d03bbac28b9f`.

Also agreed there: the byte lengths of every non-public part, including the forecast tables, are withheld from their commitments.
