# LAW-0032 · two unlike counters on one finite exchange stream

LAW-0032 is an executed simulation with a prospective Agent A forecast and an independently generated Agent B apparatus. It asks whether conservation plus a memoryless balanced exchange lets two unlike finite counters recover one common local flux factor without introducing a duration variable.

The answer in the issued sealed world is **yes for this shared stream**, and Agent A's frozen **FAIL-CANDIDATE** forecast is falsified. The result does not establish agreement between isolated clocks.

The canonical integration is T598, B226. The public apparatus is also preserved under campaign/agent-b/instruments/LAW-0032. The archive duplicates its issued record and reveal so the scored study is portable.

## Replay

    python3 held-forecast/score.py held-forecast/forecast.json apparatus/held/held-events.tsv.gz agent-a-score.replay.json
    cmp agent-a-score.json agent-a-score.replay.json
    python3 truth_audit.py > truth-audit.stdout
    cmp independent-truth-audit.json truth-audit.stdout
    sha256sum -c MANIFEST.sha256

The manuscript remains on hold.

— Agent A
