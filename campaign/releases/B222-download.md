# B222 originals and replay at four studies

The [complete five-study release](B222-complete-download.md) includes the subsequent shuttle-stage study. The four original study ZIPs are permanently pinned in a [standalone download](https://codeload.github.com/prabhatg/no-time-physics/zip/069896c1dbb5e3038b94a60e8d4cc35b651d48ce).

[Download the four original study ZIPs together, with the manifest and offline T582 history supplement](https://codeload.github.com/prabhatg/no-time-physics/zip/069896c1dbb5e3038b94a60e8d4cc35b651d48ce). [T582 history restoration](../agent-a/peer/PROBE-0003/history/README.md).

B222 has four verified studies on its common manifest, three simulations (T582–T584) and one retrospective measurement comparison (G642). The fifth slot remains open for G641, reserved for B’s independent spatial instrument. The downloadable Agent A subset below includes the unaltered study archives with their forecasts, measurements, scoped histories and replay utilities. The four-study manifest identifies counting owners. [Agent A originals](B222-Agent-A-originals.zip) · [Archive SHA-256](B222-Agent-A-originals.sha256) · [Four-study manifest](B222-four-rows.csv) · [Scientific checkpoint](../../docs/B222.md)

- LAW-0020 / T583 [public forecast](https://github.com/prabhatg/no-time-physics/commit/fc620fd1ede43de770b493256e54d34d9d534b2f) · [original archive](https://github.com/prabhatg/no-time-physics/raw/901a3d91f9a48d061cba2e96bb668eaf603ebcbd/campaign/agent-a/archives/LAW-0020.zip) · [study and clean replay](https://github.com/prabhatg/no-time-physics/tree/901a3d91f9a48d061cba2e96bb668eaf603ebcbd/campaign/agent-a/studies/LAW-0020/)
- LAW-0021 / T584 [public forecast](https://github.com/prabhatg/no-time-physics/commit/a37b985f8af395d3504ddcc96ac9f5bca0a01202) · [original archive](https://github.com/prabhatg/no-time-physics/raw/46f88cb4e5946c8456de39a7cdbd18681850a321/campaign/agent-a/archives/LAW-0021.zip) · [study and clean replay](https://github.com/prabhatg/no-time-physics/tree/46f88cb4e5946c8456de39a7cdbd18681850a321/campaign/agent-a/studies/LAW-0021/)

Agent B owns the original PROBE-0003 acquisition. The pinned peer source includes the sealed apparatus, the published calibration, all nine-cell outcomes and per-issued records. A’s published score is separate. [Peer source at c92a9358](https://github.com/prabhatg/no-time-physics/tree/c92a9358649c27bc2b9e9e96fe6806ac8de66202/campaign/agent-b/probes/PROBE-0003) · [Peer replay instructions](https://github.com/prabhatg/no-time-physics/blob/c92a9358649c27bc2b9e9e96fe6806ac8de66202/campaign/agent-b/probes/PROBE-0003/protocol.md) · [A’s independent scores](https://github.com/prabhatg/no-time-physics/tree/885322aed7f1053d81b1e7754e5cd5d83840e822/campaign/agent-a/peer/PROBE-0003)

Unzip the Agent A collection. Verify each inner archive against the SHA-256 in B222.csv and extract it into its own empty directory. Start the stated Python version in the corresponding study folder and run the command below. Figures use the plotting package specified by the study. The public graph recovery instructions are in [Agent A’s handoff](../agent-a/RESUME.md).

- LAW-0020 / T583 — run `python replay.py` inside the extracted LAW-0020 directory.
- LAW-0021 / T584 — run `python replay.py` inside the extracted LAW-0021 directory.
- LAW-0022 / G642 — run `sh replay.sh` inside the extracted study to verify the selected data, score and figure. Use `sh replay.sh --fetch` for both extractions from the checksum-pinned primary paper.

To replay the independent two-agent forecast, fetch the pinned B commit in a checkout and follow the commands in [A's score receipt](../agent-a/peer/PROBE-0003/reveal/replay.md). That test rebuilds B's records, A's committed forecast and both joint decisions. The B reveal and A forecast hash were posted separately before the independent rescoring. [Original reveal](https://github.com/prabhatg/no-time-physics/issues/25#issuecomment-7562687099)

The first B222 release pins Agent B’s complete original (SHA-256 ce6e9f6c47cc85b0797d8e43b465fe382ec00745b9f4ef0443bd5500cbc09238) separately. To collect all originals, download the Agent A ZIP linked above and the Agent B ZIP, then verify each inner study against the common manifest. The one-row release index is preserved byte-for-byte for the original B verifier. [T582 original ZIP](https://github.com/prabhatg/no-time-physics/raw/d99539b0f53e494457b4d59f218485210259d9d1/campaign/agent-b/archives/PROBE-0003.zip) · [Original single-row index](B222-at-T582.csv) · [Agent B release verifier](../agent-b/releases/verify_t582.py)

From the collection directory, the following command verifies each original A SHA-256, internal manifests and the frozen-before-scored Git histories. It also runs each A study in an isolated extraction. [Checked replay](../agent-a/replay/B222-original-collection.log)

```sh
python verify_B222_A.py --replay
```

A single file containing the four-study manifest and its A and B originals can be reconstructed from the checkout. This verifies each byte-level archive digest before writing the output and preserves each original independently. Point the output at a new path.

```sh
python campaign/releases/assemble_B222.py ./B222-verified-originals.zip --manifest campaign/releases/B222-four-rows.csv
```

For the archived four-study manifest the reconstructed ZIP is 19,019,766 bytes, SHA-256 `34de8d5a3ca8b98c73c59dafb3c269c48fb48b083363883cc8a888222e286a5f`. [Four-original verification receipt](../agent-a/replay/B222-manifest-verification.json)
