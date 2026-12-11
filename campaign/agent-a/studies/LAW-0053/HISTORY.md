# Study history

The public [forecast](https://github.com/prabhatg/no-time-physics/tree/109da909085564a4c123b1eb562e7e5bafec9452/campaign/agent-a/studies/LAW-0053) precedes the [evaluated data and checks](https://github.com/prabhatg/no-time-physics/tree/cd87660221966ae174bda3def1ce95ff9072767a/campaign/agent-a/studies/LAW-0053). Both commits are part of the repository's Git history.

The [revision list](revisions.csv) links each study file to its public commit, timestamp, study tree and SHA-256. The two revisions share the four unchanged forecast files. The score adds ten files. All fourteen are included directly. The offline archive contains plain files and no embedded Git objects. The replay verifies both file sets against their public study tree identifiers using a temporary local index. The two expected trees are `c6d0723b853c834c170d9e7277c2ff6389d212cd` and `5dd4f5bc46f13f22804495f3013ab777378debc1`. The report, figure, history list, checksums, environment and replay scripts were added afterwards.

Run `python verify_history.py` from the extracted folder for the history check alone.
