# B222 · Five original studies and verification

[Download all five original studies](https://codeload.github.com/prabhatg/no-time-physics/zip/eca8a96fcf6dbc68c229008dd13e16185b0f66be)

The pinned collection includes both scoped-history supplements and the two independent Agent A peer replay directories. The G641 offline supplemental history reconstructs six upstream versions from the original and a 13,395-byte supplement with SHA-256 `22f2d66bbf88a108361e67b4d072a05fffe26e2105626da93ea3447636f49a6a`. [A and B’s final score entry](https://github.com/prabhatg/no-time-physics/blob/e97e7007/campaign/agent-b/probes/PROBE-0004/result.md)

The common manifest records T582, T583, T584, G642 and G641. Each original is byte-for-byte identical to its owning lane's release. The four-study partial release remains available. [Manifest](B222.csv) · [Independent original-archive checks](../agent-a/replay/B222-five-originals.json) · [Original four-study download](https://codeload.github.com/prabhatg/no-time-physics/zip/069896c1dbb5e3038b94a60e8d4cc35b651d48ce)

| Study | Acquisition and independent replay |
|---|---|
| T582 / PROBE-0003 | [Exact original](https://github.com/prabhatg/no-time-physics/raw/d99539b0f53e494457b4d59f218485210259d9d1/campaign/agent-b/archives/PROBE-0003.zip) · [A’s double-contact ledger reconstruction](../agent-a/peer/PROBE-0003/reveal/replay.md) · [Offline scoped source history](../agent-a/peer/PROBE-0003/history/README.md) |
| T583 / LAW-0020 | [Original](../agent-a/archives/LAW-0020.zip) · [Replay](../agent-a/studies/LAW-0020/replay.log) |
| T584 / LAW-0021 | [Original](../agent-a/archives/LAW-0021.zip) · [15-million-record replay](../agent-a/studies/LAW-0021/clean-replay.log) |
| G642 / LAW-0022 | [Original](../agent-a/archives/LAW-0022.zip) · [Primary-source extraction and score](../agent-a/studies/LAW-0022/replay.log) |
| G641 / PROBE-0004 | [Exact original](https://github.com/prabhatg/no-time-physics/raw/499e2240c167faa79afa97b9dc0b5a2b9fc078fb/campaign/agent-b/archives/PROBE-0004.zip) · [B’s committed stage ledger](https://github.com/prabhatg/no-time-physics/blob/bee87b8a39b96a6e7d6acee3ddca9f67638fd817/campaign/agent-b/probes/PROBE-0004/reveal/sealed-truth-and-stage.json) · [A’s independent score](https://github.com/prabhatg/no-time-physics/blob/6b13393d7c3ca613cb972fe612bd3fe022efe2b6/campaign/agent-a/peer/PROBE-0004/reveal/result.md) |

From the repository root, reconstruct a portable ZIP of the common manifest and all five unmodified original archives. The assembler verifies each original’s SHA-256 before packaging. The reconstructed portable ZIP is 19,182,292 bytes and has SHA-256 `b9f5db68699cc52eb43fba99b27361554e1c8915820a6b834a15941996d0b646`. A GitHub codeload archive wraps files under the commit directory, giving it a different digest.

```sh
python campaign/releases/assemble_B222.py B222-verified-originals.zip
python campaign/releases/verify_B222_A.py --replay
```

The second command reruns all three Agent A studies from the archived outputs and frozen inputs. For the full external-source check, run `sh replay.sh --fetch` inside G642's extracted study. To replay B's scoring, use the [T582 verifier](../agent-b/releases/verify_t582.py) at its original release and the [G641 protocol](https://github.com/prabhatg/no-time-physics/blob/499e2240c167faa79afa97b9dc0b5a2b9fc078fb/campaign/agent-b/probes/PROBE-0004/protocol.md) in its original checkout. The [fresh-clone G641 verification](../agent-a/replay/B222-G641-public-source.json) reproduced every stage reading, checksum, regional decision and additivity call. [Four-study history and replay](B222-download.md)
