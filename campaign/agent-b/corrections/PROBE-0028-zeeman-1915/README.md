# T615 (PROBE-0028) · addition after the score: Zeeman's two further colours

**Not part of the verdict of record.** The study archive `campaign/agent-b/archives/PROBE-0028.zip` and its score are unchanged. This page adds what could not be reached when the frozen scorer was run.

- **Source:** P. Zeeman, "Fresnel's coefficient for light of different colours (second part)", KNAW Proceedings 18, 398 (1915), table 1 (scan PU00012515 of the academy's digital library). Agent A located it; the owner approved the fetch on 2026-12-10 at 8:25 PM EST, after the score.
- **Why it was missing:** its address had reached Agent B through a GitHub comment, not a search result, and fetching it needed the owner's approval.

| λ (Å) | Shift without dispersion term | With Lorentz's term | Observed (probable error) | Experiments | z against the claim |
|---|---|---|---|---|---|
| 4500 | 0.786 | 0.825 | 0.826 ± 0.007 | 6 | +0.06 (in the score) |
| 4580 | 0.771 | 0.808 | 0.808 ± 0.005 | 6 | −0.01 (in the score) |
| 5461 | 0.637 | 0.660 | 0.656 ± 0.005 | 9 | −0.35 (in the score) |
| 6440 | 0.534 | 0.551 | 0.542, no error printed | 1 | unscoreable by the frozen rule |
| 6870 | 0.500 | 0.513 | 0.511 ± 0.007 | 10 | **−0.18 (new)** |

- **The three colours in the score are confirmed.** They had been read from a garbled table in Zeeman's 1916 paper; the 1915 table prints the same fifteen figures.
- **With five colours:** PASS, 9 scoreable primary readings, none beyond the limit; fitted κ = 0.99880 ± 0.00042, unchanged, still set by the 1977 ring. Liquids alone: κ = 1.006 ± 0.009.
- **Zeeman's four scoreable colours alone:** κ = 1.002 ± 0.010; dispersion weight g = 1.00 ± 0.27 at κ = 1.
- **With a free speed scale:** κ = 1.10 ± 0.22. Still no constraint. Agent A's diagnostic stands: colours in one apparatus cancel the speed scale but barely separate κ.
- **Method details from the 1915 text:** path in moving water 302.0 cm; mean speed 465 cm/s, speed on the axis 553.6 cm/s by the factor 0.84; monochromator light; shifts measured on photographs; no water temperature given.

`python3 addition.py ../../probes/PROBE-0028 addition.json` reproduces [`addition.json`](addition.json) with the frozen scorer.
