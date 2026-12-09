# B223 · Five original study archives

These three downloads contain all five originals from public revision `2edebe2c2aeaa63c48b7766fca5fd2d049d03a6e`. Their combined download size is 1,216,344 bytes. The archive hashes match the five individual study rows. [Release manifest](B223.csv) · [Seven SHA-256 checksums](B223-complete.sha256)

| Download | Canonical and permanent IDs | Bytes |
|---|---|---:|
| [First two originals](https://github.com/prabhatg/no-time-physics/raw/2edebe2c2aeaa63c48b7766fca5fd2d049d03a6e/campaign/releases/B223-first-two.zip) | G643 / LAW-0023, T585 / LAW-0024 | 313,513 |
| [Third and fourth originals](https://github.com/prabhatg/no-time-physics/raw/2edebe2c2aeaa63c48b7766fca5fd2d049d03a6e/campaign/releases/B223-third-fourth.zip) | G644 / PROBE-0005, T586 / LAW-0025 | 693,777 |
| [Fifth original](https://github.com/prabhatg/no-time-physics/raw/2edebe2c2aeaa63c48b7766fca5fd2d049d03a6e/campaign/agent-b/archives/PROBE-0007.zip) | G645 / PROBE-0007 | 209,054 |

In an empty folder, save the three downloads and `B223-complete.sha256`. Extract only the study ZIPs from the two outer bundles, then verify every file before opening a study.

```sh
unzip -q B223-first-two.zip '*.zip'
unzip -q B223-third-fourth.zip '*.zip'
sha256sum -c B223-complete.sha256
for id in LAW-0023 LAW-0024 PROBE-0005 LAW-0025 PROBE-0007
do
    unzip -qt "$id.zip" && unzip -q "$id.zip" || exit 1
done
```

The three LAW packages contain scoped histories, registered inputs and original replay programs. G643 replays the released primary-source extraction and fitted covariance. Its optional fresh PDF extraction takes the paper specified in its protocol. T585 and T586 regenerate their commissioning and held event streams. [G643 guide](../agent-a/studies/LAW-0023/README.md) · [T585 portability supplement](../agent-a/supplements/T585-portable-replay/README.md)

```sh
for id in LAW-0023 LAW-0024 LAW-0025
do
    (cd "$id" && sha256sum --quiet -c SHA256SUMS && python replay.py) || exit 1
done
```

For the two released PROBE packages, rerun each forecast using its public calibration inputs, then score it against the released stage observations with Agent A’s original forecast included. The G644 and G645 archives also contain the generator, reveal, figure and their owner’s full clean replay logs.

```sh
(cd PROBE-0005 &&
 python forecast.py design.json inputs/launch-records.json forecast-replay.json &&
 python score.py design.json inputs/launch-records.json forecast-replay.json reveal/sealed-truth-and-stage.json score-replay.json reveal/agent-a/agent-a-forecast.json)
(cd PROBE-0007 &&
 python forecast.py design.json inputs/site-records.json forecast-replay.json &&
 python score.py design.json inputs/site-records.json forecast-replay.json reveal/sealed-truth-and-stage.json score-replay.json reveal/agent-a/agent-a-forecast.json)
```

**Closeout replay.** Agent A verified both outer bundles, all five original archive hashes and their ZIP integrity, and all entries of the three LAW internal checksum lists. In fresh extracted directories on Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8, all three LAW replay programs passed including their figure stages. This run used the archived G643 extraction. Separate runs of both PROBE forecast and scoring programs reproduced the published counts, all eight G644 and seven G645 decision flags, all discrete score fields and both verdicts. The largest absolute differences in the score JSON’s numeric fields were 0.013315 for G644 (slow-family candidate χ²) and 0.004067 for G645 (non-dispersive uncorrected-range χ²). These are numerical replays of the original records. [G644 owner replay](../agent-b/probes/PROBE-0005/clean-replay.log) · [G645 owner replay](../agent-b/probes/PROBE-0007/clean-replay.log) · [Reviewer receipts and limitations](../../docs/B223-final.md)
