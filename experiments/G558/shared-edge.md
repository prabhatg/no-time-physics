# Exact shared-edge check

Lean 4.14.0 checked `ClosedFlux.outer_holonomy`: the replacement (A,B)→(At,tB) for an involution t keeps AB fixed. Each matrix element of the shared-edge Laplacian therefore lies inside a fixed outer-product sector, and its unitary exponential preserves the probability of that sector. The latter operator statement is an analytical consequence. The scoped numerical study also applies a separate initial left-edge operation that can change AB. Run `lean SharedEdge.lean` for the algebraic subclaim. This post-score check adds no new detector shots.
