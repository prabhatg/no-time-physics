# LAW-0028 frozen forecast

This directory is the prospective, target-blind freeze for issue #59. Run:

```sh
python predict.py
python -m unittest -v test_score_roots.py
```

After the freeze is public, extract all seven roots into the schema used by `test_score_roots.py`, then run `python score_roots.py observed-roots.json`. A second reader must fit the raw EMM-shift file independently. The manuscript remains on hold.
