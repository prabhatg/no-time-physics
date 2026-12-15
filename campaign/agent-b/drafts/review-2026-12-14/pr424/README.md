# Agent B scripts for the LAW-0194 review (#424)

- `fv_b.py` → `fv_b.out`: the covariant contact of #423 (both orderings, relativistic legs) on a periodic ring of length L = 2πk with exact lines √(1+p²), scored at P = 2 exactly as LAW-0193/0194. The score tends to 1/√2 when the pair is box-sized (κL ≲ 1, weak coupling) and to 1 when it is localized (κL ≳ 10). So the covariant moving-gap target in a finite box at weak coupling is 1/γ, not 1 (moving-frame finite-volume effect, Rummukainen–Gottlieb 1995).
- `replay-tail.out`: tail of `bash replay.sh` on #424 (Verified LAW-0194, 1m40s, one core).

Python 3.13, NumPy, SciPy 1.18.1.
