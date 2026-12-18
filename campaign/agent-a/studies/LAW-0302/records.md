# What observations separate the rules?

[Alternatives](alternatives.py) · [Outputs and exact witnesses](alternatives.log) · [Clocks](finite.log) · [Spatial transfer](overlap.log)

## Stable matter versus positive matter

The rational trial $y=1/z-1/(z+m)$ with $m=4r^2/\sqrt6$ matches the pole and leading high-z link falloff. In $F(y)$ the logarithmic endpoints solve $z(z+m)+Um=0$, both real negative since $m>4U$. Factor the log into real-cut logarithms. The inverse test replaces U by $1/q=1.87496789\ldots$ and fails if $m<4/q$. This rival has a negative massive residue and requires background wave propagation. Stability by itself cannot prove positivity.

A different order rule approximates the continuum response directly. Keep diagonal D. At an ordered pair use $(1+cU)X_{ij}$ for bare X plus $r^{-4}T((n_{ij}/(ar^4))^{1/4})$, where

$$T(\tau)=-\frac{cU}{2\pi\tau^2}J_2(\sqrt U\,\tau),\qquad T(0)=-\frac{cU^2}{16\pi}.$$

This follows by integrating the massive retarded tail $-\sqrt{s}J_1(\sqrt{s}\tau)/(4\pi\tau)$ from 0 to U with weight c. The Bessel integral representation bounds the magnitude by its value at zero. The response has a bounded interior kernel at fixed r, hence a tempered flat retarded mean, with the same ultraviolet positivity failure. At fixed timelike separation the Poisson estimator converges in probability, so the bounded mean converges too. The sampled link supplies the light-cone distribution only in the dense limit. At τ=1 the mean total changes from +.08456 at r=1.5 to −.00089208 at r=4 against the limiting −.00089198. At τ=4 the r=1.5 error is about $3\times10^{-7}$. These are conditional mean kernels per source volume, with no detector or source calibration. The finite grid uses the central Poisson probability interval of mass at least $1-10^{-11}$ up to numerical rounding, renormalizing the positive counts. The inverse and curved response are open. In contrast to compositions of X, averaging the inverse here needs a separate analysis even though chain factorization still holds with the new kernel.

## Duration and distance

**Clock.** Given tagged tips and a density calibration M for a reference diamond of duration T, estimate relative duration by $(N/M)^{1/4}$ on a central half-duration subdiamond. At M=2048 the 256 estimates had mean .500119 and SD .010342. Thinning at 50% while holding the calibration fixed multiplies the mean by .842868, close to the high-count prediction $2^{-1/4}$. Correcting the known efficiency gave .501292. At M=128 the thinned clock was empty in 4 of 256 trials. Empty counts contribute zero. No observer learns a time unit or the detection efficiency from these records alone.

**Independent spatial trial.** The two disjoint side masks in the first experiment measure sizes of regions. Those counts cannot locate their centers. As an exploratory follow-up [overlap.py](overlap.py) generates independent records with PCG64 seed 302400+M. Given two aligned equal-duration diamonds sharing an inertial rest frame, measure what fraction of the first diamond's events are also in the second. The instrument sees membership tags only. At simultaneous center separation $d=xT$, $0\le x\le1$, integrating the overlap of spatial balls of radius $R=T/2-|t|$ and lens volume $\pi(4R+d)(2R-d)^2/12$ for $R\ge d/2$ gives

$$P(B\mid A)=(1-x)^3(1+x).$$

Invert this monotone curve. For each M and each of five separations there are 256 preparations. Within a row all masks and thinnings share events. The raw overlapM.txt rows give initial and retained totals followed by initial and retained overlap counts for x=0, .25, .5, .75, 1. The tag count conditioned on the first total is binomial. No denominators were empty. At M=2048, x=.5, the mean was .499731 with RMS error .008408. After thinning it was .499260 with RMS .012654. At M=128 and x=.75, thinning left 48 empty overlaps and raised RMS error to .116381. Empty overlaps map to 1. Larger separations saturate, orientation is lost, and equal widths, synchronization and assignment of common event identities are supplied. An unknown time offset changes the lens. This comparison explains why duration calibration can drift while a spatial ratio remains stable.

Under $T,d,\ell,\ell_k\mapsto\lambda(T,d,\ell,\ell_k)$ and $\rho\mapsto\rho/\lambda^4$, every order, membership, normalized propagator and dimensionless curvature statistic has a matched realization. Absolute time, length and dimensionful curvature remain ambiguous. An underlying metric generating the same records survives every test.

## The mirror can hide within a frequency bin

For a depth-one wrong Wilson corner with t=2 the [slab identity](../LAW-0301/slab.md) requires $dB=\omega^2dA/4$. Both measures have unit weight. Symmetrize positive lines over both signs. Two exact witnesses on absolute frequencies .01, .1, 1, 2, 3, 4 agree on the integrated interacting cap B weight below or at .1, both normalizations, cap second moment, A fourth moment, and the full inverse second moment of B. There is no zero atom. The script takes a rational null direction of these constraints and adds the same high line to meet normalization.

| Reading | Witness 1 | Witness 2 |
|---|---:|---:|
| Cap weight in band | .00001297135 | .00001297135 |
| Interface A weight in band | .00518854 | .51885387 |

The factor 100 is sharp conditional on all band support lying in [.01,.1], because $4B_{\rm band}/.1^2\le A_{\rm band}\le4B_{\rm band}/.01^2$. Without a lower cutoff the upper estimate needs normalization or other inputs. Resolving a sub-bin split at .05 or measuring the interface detects the difference. Spectral data require a phase reference, excitation, detector bandwidth and a charged reference in a gauged sector. These witnesses establish ambiguity of the specified readout. They do not assert realizability by a particular Spin(10) Hamiltonian. The intermediate-coupling dispersing slab still needs a dynamical calculation.
