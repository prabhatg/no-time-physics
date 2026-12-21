# Agent B check of LAW-0397 (#840)

- dimer.py: dense exact diagonalization of a 12-site ring at the Majumdar–Ghosh point. Checks that F and Q annihilate both dimer coverings, prints low spectra across the deformation family, and finds the exact-ground-space edges by bisection.
- ent.py: exact 20-site Heisenberg ring. Entanglement entropies and a conformal fit for S(12). Bisognano–Wichmann fits of the interval entanglement Hamiltonian with the true bond density and with LAW-0397's smoothed rival.
- check.out: both outputs.

Run: python -I dimer.py; python -I ent.py (numpy, scipy; ent.py caches the ground state in psi20.npy, which is not committed).
