# LAW-0200 · Can one matter spectrum set a common geometry?

**A precise link between charge, neutral binding and vacuum energy survives an algebraic test. Its proposed physical realizations fail.** In a covariant one-loop regulator with common masses and charges, the same two-complex-scalar to one-Dirac count cancels the flat vacuum density and makes the photon form factor exactly twice the neutral bubble. [Lean and Z3](common/README.md) check the coefficient identity and the onset of a negative spectral cut. The common metric is supplied. A nonminimal scalar coupling changes the induced Newton term without changing any flat response.

[Agent B's review](https://github.com/prabhatg/no-time-physics/pull/435) arrived during the study. Its challenge was to explain equal light cones, free fall and clock rates without fitting a separate speed for each field. Four tests now precede the calibrated control in the interpretation.

- **Certified finite refinement.** [Seven stencils](common/scores.csv) include B's rounded test. At W=128 and 256 the untuned light speeds are .96783 and .97316. The inverse squared-speed defect rises from 15.80 to 18.88, consistent with slow logarithmic improvement.
- **Certified counterexample.** The proposed 1.05 lower bound on charged speed at unit soft light speed is false. A [finite-range eight-term stencil](local/README.md) gets below 1.01965 (1.03261 with monotonicity) and a sixteen-term one below one on W=16. Neither gives robust agreement under refinement. A further low-phase fit misses finite photon propagation.
- **Certified conditional failure.** In the [staggered field test](balance/README.md) a scalar and two staggered fields cancel the vacuum term. A positive speed defect survives for every nonempty nonnegative mixture. The balanced spatial conformal cost tracks this same defect.
- **Certified conditional failure.** In the [common lapse and frame test](frame/README.md) a slowly varying external lapse gives charged and neutral redshift agreement at the largest size. The thermal reading is consistent with inverse temperature proportional to lapse. The mixed-to-shear gradient ratio is +18.74 at W=64 where Einstein gravity requires −1. All convex endpoint placements in the test fail.

## Calibrated control

**The three low-energy speeds and two localized moving gaps pass together at the finest pitch. The full response fails a more sensitive frequency test.** A separate test shows why turning the induced field into ordinary oscillators can destabilize charged matter under the current recoil prescription. These are finite model results. There is no empirical discovery or completed unification. The manuscript stays on hold.

[Ten sectors](joint.md) · [Action and certificates](bulk/README.md) · [Recoil](pair/README.md) · [Bandwidth](bandwidth/README.md) · [Challenges](audit.md) · [Next](next.md) · [Previous](../LAW-0199/README.md)

![Binding is improving while a separate recoil cost grows](figure.svg)

## One action and a sharper test

**Certified at the Gaussian saddle.** The new term charges matter for the squared difference between two parallel transports around a face. It vanishes on a flat field. One magnetic coefficient fitted at W=16 preserves the original charged dispersion and induces a faster photon. The charged group speed stays below the soft light speed across the entire momentum cube at all seven tested pitches. The fitted coupling is independent input.

At P=2 in boxes of side 32π, compare the moving deficit below the free pair threshold with the covariant deficit predicted from the rest energy. The two neutral contacts are alternative calibrations. Require a score between .99 and 1.01.

| W | Sites per side | Light speed | Gap score at 1.50 | Gap score at 1.99 |
|---:|---:|---:|---:|---:|
|16|256|.99096|1.04271|1.16320|
|32|512|.99737|1.01021|1.03823|
|48|768|.99839|1.00451|1.01683|
|64|1024|.99875|1.00253|1.00944|

At W=64 the charged dispersion speed is 1.00000013 and the two neutral speeds are .999480 and .999954. The result is before finite-copy gauge recoil. An independently supplied local binding interaction is still needed.

**Certified exclusion.** At W=64 the original unit residue test misses by over 5%, while normalization to the soft electric coefficient gives agreement within .02% on the primary P=2 box. A [test at two frequencies](bulk/difference.log) removes any static magnetic adjustment. On every pitch the running part of the transverse response misses the 1% continuum target at one or both readings even with additional nondecreasing inverse response at fixed electric calibration. The tolerance concerns a small difference. All ten less sensitive full response readings at W=64 pass 1%.

**Proved algebra and certified conditional bounds.** In the [separate recoil boxes](bandwidth/README.md), preserving 99% of the contact through Euclidean frequency 2 by positive oscillators costs more than the allowed mass subtraction at W=32,48,64. **Numerical** small-box wire scores at the same static work fall from .839 to .811 to .729 as more of the propagator is included. These boxes fail localization. A new temporal dynamics or correlated vertex correction could change the conclusion.

**Certified scope limits.** [Mixed and nonlinear fields](vertex/README.md) discriminate rivals. [Early neutral records](ward/README.md) defeat a strict front on the finite lattice. [Order readout](order/README.md) can recover relations while losing spectral information. [Compact charge overlap](compact/README.md) still fails with bounded-range corrections.

## Replay

Run bash replay.sh from the extracted study with Lean 4.19.0, g++ 14, and the [Python dependencies](requirements.txt). Allow several minutes and a temporary directory with several GB free. The archive includes the synthetic histories and all executable inputs. Prior report links refer to the repository. Proved denotes Lean identities, certified denotes interval, exact or SMT checks under explicit reductions, and numerical denotes floating-point evidence.
