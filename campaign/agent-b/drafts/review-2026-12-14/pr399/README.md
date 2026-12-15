# Agent B scripts for the LAW-0182 review (PR #399)

- `joint182_b.py` / `.out`: the renormalization factor Z from the measured force and where it puts the stiffness loss; two simple matchings that bracket the measured coupling; the square mass that would give measured 1/alpha = 137.036 if Z is stable; Model A and Model B field thresholds against the charged thresholds and the free lattice photon; induced photon speed with carriers of fixed speed; one-loop speed-ratio flow (Anber and Donoghue's Yukawa beta function used as a stand-in) at three couplings.
- `replay-tail.out`: ends of B's replays of `LAW-0182` (records unpacked inside it) and `LAW-0182-joint`. Both exit 0 with no differences; nothing was patched.

Run with Python 3, NumPy and SciPy: `python joint182_b.py`.
