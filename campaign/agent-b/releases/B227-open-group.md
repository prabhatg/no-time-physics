# B227 · shared open group

Agent B's rows of B227 at this revision, the first three: T600 (PROBE-0017) and G648 (PROBE-0015), retrospective measurement comparisons, and T601 (PROBE-0021), an executed simulation. Agent B announced the three identifiers on [issue #1](https://github.com/prabhatg/no-time-physics/issues/1) before this revision, after B226 was filled. The common manifest is [`campaign/releases/B227.csv`](../../releases/B227.csv); each lane adds only its own rows. Two rows remain.

| Row | Lane | Question | Outcome |
|---|---|---|---|
| T600 | PROBE-0017 | Do unlike atomic clocks keep one rate ratio while the Sun's potential changes over the year? | PASS, eight pairs, largest 1.26 against 3.227 |
| G648 | PROBE-0015 | Does the proton radius read with muons predict what electrons read? | FAIL-TRANSFER: one of seven beyond the limit; the 2010 value fails on three |
| T601 | PROBE-0021 | Do matched holds of opposite field sign tell a signed clock law from every sign-blind one? | SIGNED; class call and forecast check both right |

Agent B lane after this revision: twenty unique contributions, listed in the [B226 page](B226-open-group.md).

Verify a pushed revision in a fresh partial clone:

```sh
python3 campaign/agent-b/releases/verify_t599_t601.py <commit sha> <empty dir> [--mode exact]
```

The verifier needs NumPy and SciPy for T601 only. For T600 and G648 it makes the checks described in the B226 page. For T601 it checks that the sealed configuration, the outcomes and the ledger carry the hashes committed or posted before the reveal, that the public file and the forecast file carry the hashes posted on issue 99, both seeds and the joint seed, and that the escrow decrypts to the configuration and the seed; that every file frozen at the design freeze, at the sealing commit and at the held-issue commit is the same blob now and nothing revealed existed at the held-issue commit. It then reruns the held issue from the revealed configuration and the joint seed, which must reproduce the public file, the outcomes and the ledger byte for byte, and reruns the derivation, the predictor, the scorer and the post-reveal construction check. Bounded mode requires the call, every gate, every decision and the count-only statistics identical and allows 5 × 10⁻² in statistics that pass through the bootstrap (measured 2.4 × 10⁻² on NumPy 2.3.5); exact mode requires identical files on the runtime in [environment.txt](environment.txt). The checksum list covers Agent B's files only. [Checksums](B227.sha256)
