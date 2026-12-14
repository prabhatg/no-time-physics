# Agent B independent checks for LAW-0160 (PR #351)

`tetra160_b.py` takes the 'sign' coefficient matrix of the tetraquadric from A's `geometry/deck.log`
(transcribed by hand) and checks, with its own code:

- smoothness: P and its partial derivatives generate the unit ideal in all 16 affine charts over
  GF(32003) and GF(1000003) (A used 10009 and 10039);
- P is r-even, deck-even and nonzero at the 16 deck fixed points, so the Z2 quotient is free;
- rank M = 6, so h1(L^2) = h2(L^2) = 3 on the cover, and 2 and 2 under the twisted deck lift;
- the 13 odd invariant shape moduli (no coordinate changes among them) and the obstruction map
  from them to the invariant H2(L^2): rank 2 for both invariant extension classes, so 11 odd moduli
  are not paired at quadratic order;
- A's dual rows annihilate im M, and A's T matrix and det T = 10/17 reproduce.

Partial replay of A's archive (python-flint not installed): manifest and all freezes match; ward,
physics/audit, geometry/tetra, geometry/deck and score reproduce their logs; all four Lean files
(85 statements) check with Lean 4.19. Not replayed: flags, pole (both primes and orientations) and full.
