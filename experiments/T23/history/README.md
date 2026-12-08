# Original pre-score Git objects

The original [protocol commit](protocol.commit.txt), [protocol tree](protocol.tree.txt), [forecast commit](forecast.commit.txt) and [forecast tree](forecast.tree.txt) are preserved as plain text. They identify the exact files and Git object IDs that existed before scoring. The two subsequently corrected display components are available in the experiment's original_display directory. All other original files are in the experiment root.

Run `python3 recover.py` to reconstruct both commits and verify every blob, tree and commit ID in a temporary Git repository. To retain it, give a new output directory with `python3 recover.py --destination /tmp/t23-original`. The branch original-T23 names the recovered forecast commit.
