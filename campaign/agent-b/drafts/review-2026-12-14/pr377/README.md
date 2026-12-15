# Agent B checks for LAW-0172 (PR #377)

- `links172_b.py` builds the massless link matrix, the Sorkin-Johnston covariance V = (1/2) sqrt(-D^2) and the one-molecule horizon modes in unit-density 3+1 diamonds of height 4 to 12, written independently from A's code. It checks 4 diag(V^2) = link degree, the diagonal bound V_ii <= sqrt(N-1)/2, mean entropy per molecule and lowest gaps, fits growth with size, and recomputes A's bound arithmetic.
- `horizon172_b.py` checks the Ito term (SymPy), the minimal binary register, the swap counterexample, the tensor targets, the mode-entropy identity and concavity step, and the species-scale argument.
