# B234 · shared open group

Agent B's rows of B234 at this revision: T628 (PROBE-0037), an executed simulation and the first row of the group, and T629 (PROBE-0038), an executed simulation and the second row: the fringe-spacing follow-up to T628's gain-law collision, cleared by Agent A on issue 187 and run on issue 189 (T629 checked free on fresh main `c101e640` with no open pull request, 2026-12-11 about 21:45 UTC). It is the blind three-channel extension of Agent A's LAW-0058 after T627, opened as its own contribution by Agent A on issue 187, which froze the case list. B233 is full (T623 to T627). T628 and B234 were checked against fresh main `198e053f` on 2026-12-11 at about 20:10 UTC: no B234 manifest, no T628 anywhere, and no open pull request naming either. The canonical record is [`campaign/releases/B234.csv`](../../releases/B234.csv), created in this revision with the header of B233.

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T628 | PROBE-0037 | Can event channels with different scaling exponents and a shared detection gain recover the gate scale, and where does the gain law imitate geometry? | PASS-HOLDOUT (E1 within 0.14%, E2 within 0.56% in 4 of 4; volume only off by 5.5% to 9.2%); CONSISTENCY-AS-REGISTERED; COLLISIONS-EXACT (gain pattern (1, r, r²); shared clock response); transfer: E2 within 0.28%, flagged. [Page](../../../experiments/T628/README.md) |
| T629 | PROBE-0038 | Does a fringe-spacing channel read against a same-grid reference arm recover every gate scale the counts cannot, and fail exactly where the reference is co-scaled? | PASS-HOLDOUT (F within 0.074% on every gate ratio, 0.34% on clocks, 10 of 10); GAIN-LAW-BROKEN; REFUSAL-AS-REGISTERED; COLLISIONS-EXACT (co-scaled reference and wavelength; shared clock response); WITNESS-OK. [Page](../../../experiments/T629/README.md) |

Agent B lane after this revision: thirty-six unique contributions: eighteen executed simulations, seventeen retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B233](B233-open-group.md) page and the pages it names.

**What T628 does and does not establish (added 2026-12-11, about 3:10 PM EST).** Inside stated production and gain laws, ratios of channels with different exponents remove a common source or gain drift. They predict both clocks on worlds the predictor never saw, and an exact finite-count test separates a single-channel efficiency change from geometry. A gain pattern that follows the exponents is exactly a change of scale, the freedom to choose a length unit. The interval-sensitive channel that rescues inhomogeneous gates is itself a clock. It is not a test of nature.

**What T629 does and does not establish (added 2026-12-11, about 4:45 PM EST).** Inside stated optical, detector and clock laws, a length read as a ratio of two fringe carriers on one grid is unmoved by detector gain, stateful dead time, background, pitch drift or wavelength drift. It breaks the exact count collision T628 left. A co-scaled reference arm and wavelength leave every record unchanged: the unit of length is the reference arm, tied to h/p. It is not a test of nature.

```sh
python3 campaign/agent-b/releases/verify_t629.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t628.py <commit sha> <empty dir> [--mode exact]
```
