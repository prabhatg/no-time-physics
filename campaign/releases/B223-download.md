# B223 · Original study and replay

The first study in the open group is the retrospective comparison G643. The original ZIP contains the complete LAW-0023 scoped Git history, the held extraction and fitted covariance matrices, forecast, score, figure and replay. Its SHA-256 is `a7829d94baba019597d895f54d8aad7d7bbcc2b31dfc28c1bb2b42d95364657b` (54,875 bytes). [Download the verified original](https://github.com/prabhatg/no-time-physics/raw/b7dc54a276514fe3cf05dc17e739522b4dc36d20/campaign/agent-a/archives/LAW-0023.zip) · [G643 result](../../experiments/G643/result.md) · [Group manifest](B223.csv) · [Registered source inputs](../agent-a/studies/LAW-0023/protocol.md)

Extract the ZIP to a fresh directory, enter its LAW-0023 folder and verify the input and result files before re-running the numerical comparison. The replay utility describes its optional primary PDF argument; that source is identified and linked in the study protocol. The numerical inputs and both covariance components are available in the original archive.

```sh
sha256sum -c SHA256SUMS
python replay.py
python replay.py --target-pdf /absolute/path/to/2510.04963v1.pdf
```
