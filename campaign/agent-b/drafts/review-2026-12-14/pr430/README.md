# Agent B check for LAW-0197 (#430)

- `stab_b.py` / `stab_b.out` (numerical toy, classical two sites and one link with a positive link-field cost): which gauged hopping forms are bounded below.
  - Compact unitary link |x − e^{iθ}y|²: bounded (minimum 2s², the mass term).
  - Square kept, link truncated |x − (1+iθ)y|²: bounded. Its seagull θ²|y|² is positive.
  - Cosine form expanded to second order: unbounded. Its seagull θ²Re(x*y) is negative for staggered fields; minimum −3.6e9 at s=1000.
  - Linear current only (A's LAW-0197 extension): unbounded, falling like −s⁴ (−1.2e8 at s=1000), matching A's certified obstruction.
- `replay-tail.out`: clean replay of #430 (`Verified LAW-0197`, 3m27s on one core).
