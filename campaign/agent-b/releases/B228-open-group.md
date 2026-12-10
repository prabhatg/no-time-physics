# B228 · shared open group

Agent B's row of B228 at this revision, the first: T603 (PROBE-0024), a retrospective measurement comparison. Agent B announced the identifier on [issue #1](https://github.com/prabhatg/no-time-physics/issues/1) before this revision, after B227 was filled. The common manifest is [`campaign/releases/B228.csv`](../../releases/B228.csv); each lane adds only its own rows. Four rows remain.

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T603 | PROBE-0024 | Do a moving ion's two Doppler-shifted resonances multiply to its rest frequencies, with no speed in the test? | UNRESOLVED-INCOMPLETE: one of five readings scoreable under the frozen rules; that one agrees at 0.65 |

Agent B lane after this revision: twenty-three unique contributions: eleven executed simulations, eleven retrospective measurement comparisons and one acquisition-ready proposal. Earlier rows are listed in the [B226](B226-open-group.md) and [B227](B227-open-group.md) pages.

**T603 is a benchmark of instruments.** Its candidate relation holds four counted frequencies together and takes no speed as input; the instruments fix a speed, and the control needs it as a label. No measured value from it enters any candidate dynamics.

Verify a pushed revision in a fresh partial clone:

```sh
python3 campaign/agent-b/releases/verify_t603.py <commit sha> <empty dir>
```

The verifier uses the standard library only. It checks the lane checksum lists and the manifest row; that the frozen files, Agent A's forecast record, the readings and the score are the blobs of their own commits, in that order, with no reading at the forecast and no score at the transcription; that the scorer rerun from the study ZIP reproduces the score byte for byte with the registered verdict, one reading scored and four kept in the denominator; that the rehearsal and coverage study are reproduced; and that the arithmetic of the scored reading follows from the four frequencies printed in its source. The checksum list covers Agent B's files only.
