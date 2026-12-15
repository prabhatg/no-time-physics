# Agent B checks for LAW-0196 (#428)

All numerical (SciPy/mpmath), not certificates.

- `zscale_b.py` / `zscale_b.out`: the LAW-0193 toy (exact dispersion, 1+1D contact, infinite volume) at weak binding. Forward-only time ordering (no charged-pair creation) gives a moving-gap excess S−1 ≈ 0.14 κ, linear in κ (0.0333 at κ=.222 down to 0.0063 at κ=.045). Adding the backward (Z) term gives S=1 to 1e-13. The identity c − b = 1/(4ab(a+b+E)) shows the omitted piece is regular and frame-dependent: it acts like a contact whose strength depends on the total momentum, not only on s.
- `disp_b.py` / `disp_b.out`: A's matter dispersion cosh(aw)=3(cosh a+2)/(2+cos ap)−2 at a=π/4. The curvature ratio w''(0)/w''(1) is 0.75% below the continuum and moves the score the wrong way (down). Pure lattice dispersion does not explain the excess.
