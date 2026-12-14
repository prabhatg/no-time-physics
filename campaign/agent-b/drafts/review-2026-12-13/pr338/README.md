# Agent B checks for PR #338 (LAW-0152)

Run from this folder with Python 3, SymPy, NumPy.

```
python screen_b.py <path to LAW-0152/charges.csv>   # writes screen_b.csv, prints gate counts
python cofactor_b.py                                 # corank-one attack on the common-label theorem
python geom_b.py                                     # cohomology vanishings, D-slopes, overlap bound, running
```

`hf_b.out` was produced by the inline snippet recorded in the review (gate d alone versus Higgs-to-lepton reachability).
`replay.out` is A's `bash replay.sh` in pinned mode at 03617719 (exit 0).
