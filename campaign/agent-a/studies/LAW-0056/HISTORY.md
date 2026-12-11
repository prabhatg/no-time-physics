# Study history

The public [forecast](https://github.com/prabhatg/no-time-physics/tree/617c09070dc0c5e575affbea44c0677d087ddade/campaign/agent-a/studies/LAW-0056) precedes the [evaluated data and checks](https://github.com/prabhatg/no-time-physics/tree/ab8a8324595d9cc722b6f68308f780ace602867c/campaign/agent-a/studies/LAW-0056). Both commits are part of the repository's Git history.

The [revision list](revisions.csv) links each study file to its public commit, timestamp, study tree and SHA-256. The two revisions share the five unchanged forecast files. The score adds thirteen files. All eighteen are included directly. The offline archive contains plain files and no embedded Git objects. The replay verifies both file sets against their public study tree identifiers using a temporary local index. The two expected trees are `6a975e0339684f00093bf00374b0a8534ec022d2` and `eadbcc1209fd9d4330138ec19c07b496f215fc5b`. The report, figure, history list, checksums, environment and replay scripts were added afterwards.

Run `python verify_history.py` from the extracted folder for the history check alone.
