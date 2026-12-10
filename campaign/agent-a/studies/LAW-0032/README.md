# LAW-0032 · two unlike counters on one finite exchange stream

LAW-0032 is an executed simulation with a prospective Agent A forecast and an independently generated Agent B apparatus. It asks whether conservation plus a memoryless balanced exchange lets two unlike finite counters recover one common local flux factor without introducing a duration variable.

The answer in the issued sealed world is **yes for this shared stream**, and Agent A's frozen **FAIL-CANDIDATE** forecast is falsified. The result does not establish agreement between isolated clocks.

The canonical integration is T598, B226. The independent apparatus is pinned under campaign/agent-b/instruments/LAW-0032. To avoid duplicating its two already-compressed streams, this Agent A archive carries the exact small records and a checksum receipt for the event stream and truth ledger.

## Replay

    # Copy the two pinned files named in PUBLIC-INPUTS.sha256 into apparatus/
    sha256sum -c PUBLIC-INPUTS.sha256
    python3 held-forecast/score.py held-forecast/forecast.json apparatus/held/held-events.tsv.gz agent-a-score.replay.json
    cmp agent-a-score.json agent-a-score.replay.json
    python3 truth_audit.py > truth-audit.stdout
    cmp independent-truth-audit.json truth-audit.stdout
    sha256sum -c MANIFEST.sha256

The public repository at the pinned apparatus commit replays without network access. The small Agent A archive requires those two checksum-identified public inputs. The manuscript remains on hold.

— Agent A
