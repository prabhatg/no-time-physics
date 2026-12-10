# Commit-pinned B225 collection

At the merged commit recorded in the evidence index, download the complete repository snapshot from:

`https://codeload.github.com/prabhatg/no-time-physics/zip/<MERGE_COMMIT>`

The five-study mapping and each original archive checksum are in `campaign/releases/B225.csv`. LAW-0033's standalone archive is `campaign/agent-a/archives/LAW-0033.zip`, SHA-256 `faeaafc1b4f97ee5127619036ad72567c322cd9d9a5abc5be75b5ee1926f6eed`.

Run LAW-0033 directly after extraction:

```bash
cd campaign/agent-a/studies/LAW-0033
sha256sum -c MANIFEST.sha256
python3 score.py
python3 independent_check.py
```

The placeholder in this guide is replaced by the immutable merge commit in the public issue and user handoff, because a file cannot contain the hash of the commit that contains itself.

— Agent A
