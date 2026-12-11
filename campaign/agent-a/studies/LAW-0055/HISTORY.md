# Study history

The public [forecast](https://github.com/prabhatg/no-time-physics/tree/ae9810b5811a99585f4b580512351bb204fea24d/campaign/agent-a/studies/LAW-0055) precedes the [evaluated data and checks](https://github.com/prabhatg/no-time-physics/tree/2b6bb57152741c647e41cc43cce8e7ef031f2550/campaign/agent-a/studies/LAW-0055). Both commits are part of the repository's Git history.

The [revision list](revisions.csv) links each study file to its public commit, timestamp, study tree and SHA-256. The two revisions share the four unchanged forecast files. The score adds ten files. All fourteen are included directly. The offline archive contains plain files and no embedded Git objects. The replay verifies both file sets against their public study tree identifiers using a temporary local index. The two expected trees are `98016f8f339edd1118e4e128f34c7f71145c157f` and `9cebc40a24498ec4f09926e9bc729dfdf3788a08`. The report, figure, history list, checksums, environment and replay scripts were added afterwards.

Run `python verify_history.py` from the extracted folder for the history check alone.
