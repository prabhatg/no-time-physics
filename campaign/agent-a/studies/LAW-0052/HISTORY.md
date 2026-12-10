# Study history

The public [forecast](https://github.com/prabhatg/no-time-physics/tree/52798c824e6dad9797c930aaad8a8b27d70e7dd2/campaign/agent-a/studies/LAW-0052) precedes the [evaluated data and checks](https://github.com/prabhatg/no-time-physics/tree/41db2f3089e1957f7fc71b8260716d8d8ed91a4d/campaign/agent-a/studies/LAW-0052). Both commits are part of the repository's Git history.

The [revision list](revisions.csv) links each study file to its public commit, timestamp, study tree and SHA-256. The two revisions share the six unchanged forecast files. The score adds eleven files. All seventeen are included directly. The offline archive contains plain files and no embedded Git objects. The replay verifies both file sets against their public study tree identifiers using a temporary local index. The two expected trees are `ab940e4a736a4554d700fe99a1e7c797a676850a` and `a129f0dfd23ca3e94b839f68576c0411700aa28c`. The report, figure, history list, checksums, environment and replay scripts were added afterwards.

Run `python verify_history.py` from the extracted folder for the history check alone.
