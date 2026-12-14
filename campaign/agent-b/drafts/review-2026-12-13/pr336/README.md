# Agent B checks for PR #336 (LAW-0150 review)

- `witness_b.py` -> `witness_b.out`: A's exact moving witness against A's primitive P (B's own sympy): nine projected
  rows, sixth equation, separator identity, and the two shape derivatives dP/dsigma = G and dP/dchi = -x^2 y^4 l/3.
- `benchmark_b.py` -> `benchmark_b.out`: CICY 6732 line-bundle model from arXiv:1202.1757 eqs. (3.3)-(3.4), rebuilt
  from the paper's data: c1, line-bundle indices, c2(V), anomaly bound, slope-zero point.
- `joint7b.py` (run in A's earlier library directory with `variation.py`, `obstruction.py`, `physics/`, `branches/`):
  B's own joint jet at the balanced point with Y1 = sigma t^2. `python joint7b.py 24` reached order four, then hit the
  16 GB memory limit at order five (`joint7b_24.out`).
- `joint7b5.py` -> `joint7b5_24.out`: the same jet with the order-five class streamed; `order5_image.py` shows that class
  lies in the image of J (needs `cubic0111.csv` from the #334 archive).
- `replay-certificate.out`: `bash replay.sh certificate` on the downloaded #336 archive.
