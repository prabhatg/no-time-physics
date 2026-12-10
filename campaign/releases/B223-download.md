# B223 through T585 · Two original studies and replay

The collection contains the exact G643 and T585 original ZIPs and a SHA-256 manifest. The collection size is 313,513 bytes and its SHA-256 is `3ea938cb867753d406891b6b4c8c08810424bebf972cd4846544e4984b400790`. [Commit-pinned collection](https://github.com/prabhatg/no-time-physics/raw/6fe896cb1859fa975b4bc042334a272eef965f5b/campaign/releases/B223-first-two.zip) · [Two-study manifest](B223.csv)

## T585 · Signed spin after ordered wall returns

The LAW-0024 archive is 258,162 bytes. Its SHA-256 is `9134c04c8c824de315bd312a8b4fc7557089f6cc60d5a8c77f89b87c7818497b`. The scoped history records freeze `7093e588f15fff05756c5e814a28b2ecf9f26b0f` and score `680bc1c688707f377d5bfe80f5bcf6ba3e2f3196`. [Download original](https://github.com/prabhatg/no-time-physics/raw/6fe896cb1859fa975b4bc042334a272eef965f5b/campaign/agent-a/archives/LAW-0024.zip) · [T585 result](../../experiments/T585/result.md) · [Scope and calibration](../agent-a/studies/LAW-0024/protocol.md)

Extract the ZIP into a fresh directory, enter its LAW-0024 folder, use Python 3.12.16 with NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8, and run the checks below.

~~~sh
sha256sum -c SHA256SUMS
python replay.py
~~~

## G643 · Phase interference in four decay bins

The first study in the open group is the retrospective comparison G643. The original ZIP contains the complete LAW-0023 scoped Git history, the held extraction and fitted covariance matrices, forecast, score, figure and replay. Its SHA-256 is `a7829d94baba019597d895f54d8aad7d7bbcc2b31dfc28c1bb2b42d95364657b` (54,875 bytes). [Download the verified original](https://github.com/prabhatg/no-time-physics/raw/b7dc54a276514fe3cf05dc17e739522b4dc36d20/campaign/agent-a/archives/LAW-0023.zip) · [G643 result](../../experiments/G643/result.md) · [Group manifest](B223.csv) · [Registered source inputs](../agent-a/studies/LAW-0023/protocol.md)

Extract the ZIP to a fresh directory, enter its LAW-0023 folder and verify the input and result files before re-running the numerical comparison. The replay utility describes its optional primary PDF argument; that source is identified and linked in the study protocol. The numerical inputs and both covariance components are available in the original archive.

```sh
sha256sum -c SHA256SUMS
python replay.py
python replay.py --target-pdf /absolute/path/to/2510.04963v1.pdf
```
