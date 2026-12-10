# Study history

The public [forecast](https://github.com/prabhatg/no-time-physics/tree/6eb60eb4cc7715de956e36e2c9bd82d659424d51/campaign/agent-a/studies/LAW-0051) precedes the [evaluated data and checks](https://github.com/prabhatg/no-time-physics/tree/ade37553dc0ddce96d282f9df62496c699a9a6ac/campaign/agent-a/studies/LAW-0051). Both commits are part of the repository's Git history.

The [revision list](revisions.csv) links each study file to its public commit, timestamp, study tree and SHA-256. The two revisions share the seven unchanged forecast files. The score adds eleven files. All eighteen are included directly. The offline archive contains plain files and no embedded Git objects. The replay verifies both file sets against their public study tree identifiers using a temporary local index. The two expected trees are `48d0731f3867715b4ba7af1725fea5457820f98e` and `57986c4bfde30672a5dad6eb181620ea57aa46fc`. The report, figure, history list, checksums, environment and replay scripts were added afterwards.

Run `python verify_history.py` from the extracted folder for the history check alone.
