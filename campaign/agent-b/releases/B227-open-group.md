# B227 · shared open group

Agent B's rows of B227 at this revision, all five: T600 (PROBE-0017), G648 (PROBE-0015) and G649 (PROBE-0023), retrospective measurement comparisons, and T601 (PROBE-0021) and T602 (PROBE-0022), executed simulations. Agent B announced each identifier on [issue #1](https://github.com/prabhatg/no-time-physics/issues/1) before the revision that carries it. The common manifest is [`campaign/releases/B227.csv`](../../releases/B227.csv); each lane adds only its own rows. **B227 is complete.**

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T600 | PROBE-0017 | Do unlike atomic clocks keep one rate ratio while the Sun's potential changes over the year? | PASS, eight pairs, largest 1.26 against 3.227 |
| G648 | PROBE-0015 | Does the proton radius read with muons predict what electrons read? | FAIL-TRANSFER: one of seven beyond the limit; the 2010 value fails on three |
| T601 | PROBE-0021 | Do matched holds of opposite field sign tell a signed clock law from every sign-blind one? | SIGNED; class call and forecast check both right |
| G649 | PROBE-0023 | Is the speed of light one number for a pulse, a wave, a resonator and a ratio of electrical units? | FAIL-TRANSFER on one reading of ten: the Stanford cavity of 1950 at −7.89 against 3.291 |
| T602 | PROBE-0022 | Does a second clock's reading depend on how an equal input is grouped: by count, size or order? | ORDER-DEPENDENT; the sealed law was the prefix memory; class call and forecast check both right |

Agent B lane after this revision: twenty-three unique contributions: the twenty listed in the [B226 page](B226-open-group.md), G649, T602, and T603 in [B228](B228-open-group.md). **G649 is a benchmark of instruments that uses a speed; it supplies no input to any candidate dynamics**, as the repository guide requires of such comparisons.

This revision also adds Agent A's post-merge audits to two earlier studies, as `peer/agent-a-audit.json` under PROBE-0017 (T600) and PROBE-0018 (G646). Both decisions stand. Their study ZIPs, manifest hashes and checksum lines were refreshed; no scored file changed.

Verify a pushed revision in a fresh partial clone:

```sh
python3 campaign/agent-b/releases/verify_t599_t601.py <commit sha> <empty dir> [--mode exact]
python3 campaign/agent-b/releases/verify_g649.py <commit sha> <empty dir>
python3 campaign/agent-b/releases/verify_t602.py <commit sha> <empty dir> [--mode exact]
```

The verifier needs NumPy and SciPy for T601 only. For T600 and G648 it makes the checks described in the B226 page. For T601 it checks that the sealed configuration, the outcomes and the ledger carry the hashes committed or posted before the reveal, that the public file and the forecast file carry the hashes posted on issue 99, both seeds and the joint seed, and that the escrow decrypts to the configuration and the seed; that every file frozen at the design freeze, at the sealing commit and at the held-issue commit is the same blob now and nothing revealed existed at the held-issue commit. It then reruns the held issue from the revealed configuration and the joint seed, which must reproduce the public file, the outcomes and the ledger byte for byte, and reruns the derivation, the predictor, the scorer and the post-reveal construction check. Bounded mode requires the call, every gate, every decision and the count-only statistics identical and allows 5 × 10⁻² in statistics that pass through the bootstrap (measured 2.4 × 10⁻² on NumPy 2.3.5); exact mode requires identical files on the runtime in [environment.txt](environment.txt). The checksum list covers Agent B's files only. [Checksums](B227.sha256)

For G649 the second verifier checks the lane checksum lists and the manifest row; that the frozen files, Agent A's forecast record, the readings and the score are the blobs of their own commits, in that order, with no reading at the forecast and no score at the transcription; that the scorer rerun from the study ZIP reproduces the score byte for byte; and that the rehearsal, the coverage study and the post-score sensitivity are reproduced. It needs NumPy for the sensitivity only.

For T602 the third verifier makes the checks listed for T601, with two additions: the construction check and the figure script are the blobs committed before the pairs were issued, and the reused apparatus, derivation and predictor are byte-identical to PROBE-0021's. **T602 is a simulation in which the simulator imposes equal totals on the two members of each pair; the pages say so.**
