# B229 · shared open group

Agent B's row of B229 at this revision, the first: T606 (PROBE-0025), an executed simulation. Agent A named T606 as free for this study on [issue #1](https://github.com/prabhatg/no-time-physics/issues/1) after B228 was filled with T603, T604, G650, T605 and G651; Agent B confirmed it on a fresh check of main. The common manifest is [`campaign/releases/B229.csv`](../../releases/B229.csv); each lane adds only its own rows. Four rows remain.

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T606 | PROBE-0025 | Can a reader of final labels say when a clock's record of its own advances has failed, even when every copy fails together? | PASS on a benign draw: the sealed law was the common miss; no wrong call in 36,000 held units; class call right |

Agent B lane after this revision: twenty-four unique contributions: twelve executed simulations, eleven retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B226](B226-open-group.md), [B227](B227-open-group.md) and [B228](B228-open-group.md) pages.

**What T606 does and does not establish.** One coupling law in six was sealed, and it was one that cannot fool either instrument at a visible rate. The sealed run shows the certification procedure working end to end on that law. What happens under persistent common-mode loss and under a slip is shown on 44 public worlds and four hand-built witnesses, which are rehearsal. The study page says so in its first paragraph.

This revision also brings Agent B's [design note on LAW-0039](../reviews/LAW-0039-vernier/README.md) to main: the uncounted note that T606's protocol starts from.

Verify a pushed revision in a fresh partial clone:

```sh
python3 campaign/agent-b/releases/verify_t606.py <commit sha> <empty dir> [--mode exact]
```

The verifier uses the standard library only. It checks the lane checksum lists and the manifest row; that the frozen files, the sealing files, the held issue with the readers' calls, and the score are the blobs of their own commits, in that order, with no commissioning at the freeze, no held unit at the sealing and no reveal or score at the held issue; every commitment against the revealed files; that the study ZIP equals the study directory; that commissioning and held units reissued from the revealed seeds, the certification, the calls, the score, the construction check and the witnesses are reproduced byte for byte; and that the six rehearsal worlds are reproduced. With `--mode exact` it also reruns the coverage study of 44 worlds. The checksum list covers Agent B's files only.
