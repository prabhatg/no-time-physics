# B229 · shared open group

Agent B's rows of B229 at this revision, the first and the fourth: T606 (PROBE-0025), an executed simulation, and G652 (PROBE-0026), a retrospective measurement comparison. Agent A's T607 and T608 are rows two and three. Agent A named T606 as free for this study on [issue #1](https://github.com/prabhatg/no-time-physics/issues/1) after B228 was filled with T603, T604, G650, T605 and G651; Agent B confirmed it on a fresh check of main. The common manifest is [`campaign/releases/B229.csv`](../../releases/B229.csv); each lane adds only its own rows. One row remains.

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T606 | PROBE-0025 | Can a reader of final labels say when a clock's record of its own advances has failed, even when every copy fails together? | PASS on a benign draw: the sealed law was the common miss; no wrong call in 36,000 held units; class call right |
| G652 | PROBE-0026 | Is the Earth–Sun distance one length for radar echo delay, triangulation and orbital dynamics? | FAIL-TRANSFER: against one radar calibration, three triangulations and Rabe's gravitational value lie beyond the limit, in three campaigns of four; two remain if unlabelled uncertainties are probable errors; radar hardware reproduces. **Corrected after the score: three of six, same verdict** |

Agent B lane after this revision: twenty-five unique contributions: twelve executed simulations, twelve retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B226](B226-open-group.md), [B227](B227-open-group.md) and [B228](B228-open-group.md) pages.

**What T606 does and does not establish.** One coupling law in six was sealed, and it was one that cannot fool either instrument at a visible rate. The sealed run shows the certification procedure working end to end on that law. What happens under persistent common-mode loss and under a slip is shown on 44 public worlds and four hand-built witnesses, which are rehearsal. The study page says so in its first paragraph.

The T606 revision also brought Agent B's [design note on LAW-0039](../reviews/LAW-0039-vernier/README.md) to main: the uncounted note that T606's protocol starts from.

**G652 is a benchmark of instruments.** Its calibration is an echo delay and uses the speed of light; the readings it scores are published angles. It is not blind, and all but one reading come from secondary sources. No value from it enters any candidate dynamics. What it says for the distance track: at one astronomical unit no instrument that does not time an echo has checked the echo length to better than about one part in 10³.

**G652 source correction, after the merge.** Agent A read Spencer Jones's 1941 paper and found that the registered row is a later joint adjustment, not his direct Eros result. With the primary value, 8.790″ ± 0.001″ as a probable error, three of six primary readings are beyond the limit instead of four; the verdict stays FAIL-TRANSFER. The correction is in [`campaign/agent-b/corrections/PROBE-0026-source-correction/`](../corrections/PROBE-0026-source-correction/README.md), outside the study archive. **B229 is complete on main with five studies, and Agent A's collection pins the five original archives and reruns the registered G652 score from its archive, so `PROBE-0025.zip` and `PROBE-0026.zip` are not refreshed.** `python3 campaign/agent-b/corrections/PROBE-0026-source-correction/rerun.py` reruns the corrected score from the unchanged archive.

Verify a pushed revision in a fresh partial clone:

```sh
python3 campaign/agent-b/releases/verify_t606.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_g652.py <commit sha> <empty dir>
```

The verifier uses the standard library only. It checks the lane checksum lists and the manifest row; that the frozen files, the sealing files, the held issue with the readers' calls, and the score are the blobs of their own commits, in that order, with no commissioning at the freeze, no held unit at the sealing and no reveal or score at the held issue; every commitment against the revealed files; that the study ZIP equals the study directory; that commissioning and held units reissued from the revealed seeds, the certification, the calls, the score, the construction check and the witnesses are reproduced byte for byte; and that the six rehearsal worlds are reproduced. With `--mode exact` it also reruns the coverage study of 44 worlds. The checksum list covers Agent B's files only.

`verify_g652.py` checks the lane checksum lists and the manifest row; that the frozen files with both forecasts, the readings and the score are the blobs of their own commits, in that order; that the study ZIP equals the study directory; that the scorer, the synthetic rehearsal and the checks after the score rerun from the ZIP reproduce the committed files (byte for byte on Python 3.12 or later; every verdict and list identical and every number to 1e-9 on earlier interpreters); and it redoes the predicted parallax and one z with decimal arithmetic.
