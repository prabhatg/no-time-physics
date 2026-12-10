# T598 simulation replay

The [study directory](../../campaign/agent-a/studies/LAW-0032/README.md) and the extracted LAW-0032 archive both contain four small apparatus records. The held folder contains held.json and held-provenance.json. The reveal folder contains config.json and SEEDS.json. MANIFEST.sha256 checks these alongside the study files. Two compressed data streams complete the inputs.

The full checkout reuses the original Git blobs for both compressed streams, so the checks below run directly from the repository root. For an extracted ZIP, first copy the two streams from the [pinned instrument](https://github.com/prabhatg/no-time-physics/tree/d35d18bd45f79dd4edf99a4683fd777996164bf9/campaign/agent-b/instruments/LAW-0032) as directed in PUBLIC-INPUTS.md. Start at the first checksum command in the extraction directory.

```sh
cd campaign/agent-a/studies/LAW-0032
sha256sum -c PUBLIC-INPUTS.sha256
sha256sum -c MANIFEST.sha256
python3 held-forecast/score.py held-forecast/forecast.json apparatus/held/held-events.tsv.gz agent-a-score.replay.json
cmp agent-a-score.json agent-a-score.replay.json
python3 truth_audit.py > truth-audit.stdout
cmp independent-truth-audit.json truth-audit.stdout
```
