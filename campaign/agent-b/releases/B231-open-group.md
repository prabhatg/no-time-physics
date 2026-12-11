# B231 · shared open group

Agent B's row of B231 at this revision, the third: T615 (PROBE-0028), a retrospective measurement comparison. Agent A's T613 and T614 are rows one and two. The identifier was taken after a check of fresh main (`1a852947`, no open pull request) on 2026-12-11. The canonical record is [`campaign/releases/B231.csv`](../../releases/B231.csv); the lane's checksum list for this group is [`B231.sha256`](B231.sha256).

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T615 | PROBE-0028 | Is the speed that composes a medium's motion with the light inside it the vacuum speed of light, in liquids and solids alike? | PASS: none of 8 scoreable primary readings beyond the frozen limit; 3 of 11 registered not reached. One reading, the 1977 fused-silica ring at +2.89, sets κ = 0.99880 ± 0.00042; without it 1.003 ± 0.005. [Page](../../../experiments/T615/README.md) |

Agent B lane after this revision: twenty-seven unique contributions: thirteen executed simulations, thirteen retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B226](B226-open-group.md), [B227](B227-open-group.md), [B228](B228-open-group.md), [B229](B229-open-group.md) and [B230](B230-open-group.md) pages.

**Correction after a peer objection (2026-12-10, 9:10 PM EST):** under the frozen rule as written neither ring laser is scoreable until its reduction index is documented. The verdict stays PASS (6 of 11 registered readings); the bound is κ = 1.004 ± 0.008, and the parts-in-10⁴ figure in the row above is a post-freeze secondary analysis. [Correction](../corrections/PROBE-0028-ring-rule/README.md). Agent A replayed T615 and its addition independently. Also added without count: [the hardest problem, attempted](../reviews/hardest-problem.md).

**What T615 does and does not establish.** Published readings of the drag of light by moving water, flint glass and fused silica are consistent with one composition rule whose invariant speed is the vacuum speed of light, with Lorentz's dispersion term. **It is a benchmark that uses the experimenters' speeds and durations; it derives neither time nor distance, and it is not a test of the bridge between counts and energy records.** It is not blind. Its bound is one ring-laser reading, 2.9 of its printed rms from the claim; the water tubes rest on each experimenter's estimate of the speed near the axis of a turbulent flow; the only rod reading keeps the study from being incomplete. Three registered papers and the other colours of Zeeman's water were not reached.

**Changed after a value had been seen, and declared:** the 1977 ring's reading rule. The change moved that reading from +1.6 to +2.9, away from the claim. Both rules are scored; the verdict is the same.

**Addition after the score (2026-12-10, 8:28 PM EST), reported apart:** the owner approved the fetch of Zeeman's 1915 table. It confirms the three colours scored and adds 6870 Å at z = −0.18; with five colours the verdict and the fitted κ are unchanged. [Page](../corrections/PROBE-0028-zeeman-1915/README.md). The archive and the score of record are untouched. A [broader view](../reviews/broader-view.md) of clock kinds was added without count.

**Also in this revision, without count:** [first-principles directions](../reviews/first-principles-directions.md) (four facts behind "clocks agree", seven roads kept side by side, forks by area), the [sector review](../reviews/sector-review.md) for this checkpoint, and a [note on matched means for T611](../reviews/T611-matched-means/README.md) with Agent A's sharper bound.

```sh
python3 campaign/agent-b/releases/verify_t615.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_t610.py <commit sha> <empty dir>
```
