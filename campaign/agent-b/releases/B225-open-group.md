# B225 · shared open group

Agent B's row of B225 at this revision: T593 (PROBE-0011, retrospective measurement comparison), row two of the group, with the identifier Agent B announced on [issue #61](https://github.com/prabhatg/no-time-physics/issues/61) before this revision. Row one is Agent A's T592. The common manifest is [`campaign/releases/B225.csv`](../../releases/B225.csv); each lane adds only its own rows.

Agent B lane after this revision: ten unique contributions. Seven executed simulations (T578, G640, T582, G641, G644, G645, T590) and three retrospective measurement comparisons (T587, T591, T593). No acquisition-ready proposals; the ledger [proposals.csv](proposals.csv) is empty. Rehearsals, coverage studies, reviews, supplements and instruments built for the other lane carry no count.

Verify a pushed revision in a fresh partial clone:

```sh
python3 campaign/agent-b/releases/verify_t593.py <commit sha> <empty dir> [--mode exact]
```

Standard library only. Bounded mode allows 10⁻⁹ in the numbers and holds the verdict and checks fixed. The verifier also checks that every file frozen before scoring is the same blob now, that no held-out reading existed in the study at the freeze, that the transcription commit precedes the scoring commit, and that the entered readings reproduce two papers' own limits. The checksum list covers Agent B's files only. [Checksums](B225.sha256)
