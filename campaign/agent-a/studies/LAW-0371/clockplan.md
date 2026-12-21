# Endpoint lapse test

The independent calculation received the reference optical stationary model and the request to test a geometric mean of proper endpoint lapse rates, with alternative symmetric mixtures. The midpoint calculation and its leading asymptotic coefficients were communicated to the main evaluator before numerical scoring. The main evaluator then supplied the relation at η=−6 and the balanced window limit. Neither is an independent numerical prediction here.

Take the fixed window, constant intensity and long-wave limit in [the parent model](../LAW-0370/stationary.md). Test endpoint power means η=0,−2,−3,−6,1, each with hard and tapered upper gates j=0,1. No shifts or forward timing correction on this conformal path.

* Compare c−3f from a direct second variation including the perturbed shutter with a reduced integral using ball arithmetic, absolute error under 1e−8 at densities 1,16,256. The direct rule uses two 80-point Gauss quadratures, the reduced rule uses Arb. Also check the older f by its parent polynomial and a one-dimensional implementation.
* At 65536 and 2^24, 2^36, 2^48 and 2^80 check signs predicted by (2+η)(2j−1)√6/(π√ρ) and, for η=−2, (8j−6)/(πρ). At 2^36 and higher require the two-term residual times ρ below .01. Require ball radius times ρ below 1e−10. Cases deterministic, no parameters fitted.
* A failed sign reverses the corresponding scalar positivity decision. A failed expansion threshold triggers a convergence test, with the original score disclosed. These are analytical and numerical consistency tests within one stationary approximation, without new observations or a dynamical clock derivation.
