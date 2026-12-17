# Positive spectra that survive the recorded moments

I audited the inference independently of the new analysis, knowing the original slab report, the proposed low bin and the target records. The bound uses the [design](design.md). The explicit fitted witnesses below are exploratory. Run `python witness.py PATH_TO_t182 | diff -u witness.log -` on the decoded records with NumPy. The only inputs are the original fields tables and matrix moments. The earlier determinant weights enter the mean and every contiguous delete-block jackknife replicate, with block lengths 16 and 32. Require both tolerances to pass. These sample-based boxes do not give a joint confidence level, control sector bias or measure transfer inversion errors.

## A narrow exclusion

For symmetric positive images on the circle of length 12, write the charged trace at t=1…6 as $C_t=\int T_{6-t}(y)dμ$, where $T_j(\cosh E)=\cosh(jE)$ and dμ is nonnegative. Absorb all thermal factors, including statistics, into dμ. This representation is a hypothesis on a symmetrized trace. The energy label is a transfer difference and need not be a vacuum particle mass.

Take $p(y)=(y-5/3)^2$, with the root near the original dominant axial energy in the cosh variable. Then $P=\int p\,dμ=C_4/2-10C_5/3+59 C_6/18$. On $1≤y≤\cosh(.55)$, p decreases and $T_5$ increases. Outside this interval p remains nonnegative. Consequently the fraction of C₁ coming from E≤.55 is bounded above by

$$
 \frac{P\cosh(2.75)}{C_1(5/3-\cosh(.55))^2}.
$$

Use the upper three-error value for P and the lower three-error value for C₁. With the full covariance of the fixed projection, the left charge fractions are at most .00086130 and .00096043, and averaging the reflected dressings gives .00072081 and .00068530. Extra squared factors at 4 or 3 weaken this bound. Under independent marginal tolerances only, the left upper estimates are .00688 and .00802. The distinction matters. A fitted transfer factor x=.6 (E=.51083) with first-observation fraction .001 matches all axial marginal entries to 2.31 errors but violates the added projection tolerance. A weaker .0001 fraction matches both tests to 1.15 errors. Thus only the larger overlap is ruled out under the stronger conditions.

## Common and split threshold ratios

The [script](witness.py) supplies positive charge weights on a finite set of transfer factors x, using $(x^t+x^{12-t})/(x+x^{11})$ as each time kernel. We found the charge weights by minimizing maximum standardized deviations on trial grids and verified the rounded examples directly. One set covers the left, right and reflected average at every measured time, the constant and both nonzero stars, and the axial P tolerance. Its lowest energies are .7721904, 1.0936247 and 1.3056365. All deviations are below 1.30 nominal errors. Distinct boundary charges can use two orthogonal copies with zero cross correlator.

Use each star's measured positive-definite two-harmonic matrix at t=0 as normalization. Multiply it by a positive mixture of symmetric images $\cosh((6-t)E)/\cosh(6E)$. Put .1 at $E=s\sqrt{E_c(k)^2-E_c(0)^2}$ and .9 at the larger of E and a chosen .94 axial or 1.35 diagonal. Both matrix weights are positive semidefinite and can be realized with degenerate levels. Let s=1 or 1.24. **Both threshold ratios 1 and .8064516 pass** on the same two measured momentum shells. Every matrix entry at all seven times lies within 1.83 marginal errors. This is an existence check for the given entrywise tolerances plus one covariance projection, not a fit to the full joint covariance. No claim of uniqueness, locality, a common infinite-volume cone or a solution of the actual Wilson action follows.
