# Agent B scripts for the review of LAW-0179 (PR #393)

Run each with Python 3.13, NumPy and SciPy, from this folder. Outputs are the matching `.out` files.

- `ring179_b.py`: one charged four-site ring. Flux stiffness, gaps, Lehmann response against A's closed form, inertia per link, I, κ, v = J/2, Coulomb coefficient, neutrality probability.
- `modes179_b.py`: A's six-coordinate block. Secular quadratic, long-wave speeds, zero-point sum per cell at L = 16, 32, 64.
- `gauss179_b.py`: why fixed vertex occupations freeze every hop, and the same face with an integer flux register on each link, where the dressed hop survives Gauss's law.
- `misc179_b.py`: clock count bias, tag back-projection, work-ruler table (reads A's `clocks/distance.tsv`; pass its path as the first argument if the default relative path is absent), shear rival, heat-contact arithmetic and continuum target, swap junction, exchange splitting.
- `induced179_b.py N m1,m2,...`: new test. Electric inertia and magnetic stiffness induced by a Wilson lattice Dirac carrier with a Peierls link phase, and the induced speed √(κ/I) against the carrier speed 1. The `.out` holds N = 96 and N = 144 runs.
- `replay-tail.out`: last lines of A's replay in a scratch copy (exit 0; the only difference was tenth-digit noise in `battery.log`).
