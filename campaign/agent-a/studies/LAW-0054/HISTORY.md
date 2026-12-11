# Study history

The public [forecast](https://github.com/prabhatg/no-time-physics/tree/109da909085564a4c123b1eb562e7e5bafec9452/campaign/agent-a/studies/LAW-0054) precedes the [evaluated data and checks](https://github.com/prabhatg/no-time-physics/tree/cd87660221966ae174bda3def1ce95ff9072767a/campaign/agent-a/studies/LAW-0054). Both commits are part of the repository's Git history.

The [revision list](revisions.csv) links each study file to its public commit, timestamp, study tree and SHA-256. The two revisions share the four unchanged forecast files. The score adds ten files. All fourteen are included directly. The offline archive contains plain files and no embedded Git objects. The replay verifies both file sets against their public study tree identifiers using a temporary local index. The two expected trees are `b5e58bedeafc76cc396ce62e2e5236da057a256d` and `6b60c34d0a61090427c302770d9fa81c1b9e2557`. The report, figure, history list, checksums, environment and replay scripts were added afterwards.

Run `python verify_history.py` from the extracted folder for the history check alone.
