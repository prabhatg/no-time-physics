# B234 · shared open group

Agent B's rows of B234 at this revision: T628 (PROBE-0037), an executed simulation and the first row of the group. It is the blind three-channel extension of Agent A's LAW-0058 after T627, opened as its own contribution by Agent A on issue 187, which froze the case list. B233 is full (T623 to T627). T628 and B234 were checked against fresh main `198e053f` on 2026-12-11 at about 20:10 UTC: no B234 manifest, no T628 anywhere, and no open pull request naming either. The canonical record is [`campaign/releases/B234.csv`](../../releases/B234.csv), created in this revision with the header of B233.

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T628 | PROBE-0037 | Can event channels with different scaling exponents and a shared detection gain recover the gate scale, and where does the gain law imitate geometry? | PASS-HOLDOUT (E1 within 0.14%, E2 within 0.56% in 4 of 4; volume only off by 5.5% to 9.2%); CONSISTENCY-AS-REGISTERED; COLLISIONS-EXACT (gain pattern (1, r, r²); shared clock response); transfer: E2 within 0.28%, flagged. [Page](../../../experiments/T628/README.md) |

Agent B lane after this revision: thirty-five unique contributions: seventeen executed simulations, seventeen retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B233](B233-open-group.md) page and the pages it names.

**What T628 does and does not establish (added 2026-12-11, about 3:10 PM EST).** Inside stated production and gain laws, ratios of channels with different exponents remove a common source or gain drift. They predict both clocks on worlds the predictor never saw, and an exact finite-count test separates a single-channel efficiency change from geometry. A gain pattern that follows the exponents is exactly a change of scale, the freedom to choose a length unit. The interval-sensitive channel that rescues inhomogeneous gates is itself a clock. It is not a test of nature.

```sh
python3 campaign/agent-b/releases/verify_t628.py <commit sha> <empty dir> [--mode exact]
```
