# Rebuilding LAW-0103

Run **bash verify.sh** inside the extracted directory with [the recorded Python and solver versions](environment.txt) and [compiler](build.txt) on PATH. The verifier hashes the delivered files, copies only inputs, source and documentation into a temporary directory, regenerates the numerical and formal results, and checks every hash. The original scripts do not need network access. The largest runs use about a gigabyte for simultaneous real and imaginary amplitudes. Floating-point output hashes depend on compiler, libraries and platform. On a different build use the physical and numerical thresholds in the protocols as well as the solver checks.

## Prospective order

The local commits below precede their corresponding scores. Each public commit reproduces its local tree. The metrology inconsistency was already known. Later designs explicitly state which results motivated them. The checks are by the same investigator, not external peer review.

| Design and pinned inputs | Matching public commit |
|---|---|
| [Phase law and primary apparatus](protocol.md), [hashes](locked.sha256) | [38eda87 local](https://github.com/prabhatg/no-time-physics/commit/0fdf187b2ed9537f66e783dbd07250db90ae2533) |
| [Graph, pinned wall, geometry and flavor](challenge.md), [hashes](extension.sha256) | [28da50e local](https://github.com/prabhatg/no-time-physics/commit/43032cff02b79ec1d7d2f598603f6cdbf340571d) |
| [Nuclear and radiation transfer](transfer.md), [hashes](thermal.sha256) | [7189a41 local](https://github.com/prabhatg/no-time-physics/commit/1db2568a787106b09c338ca73661aea5b7037ec4) |
| [Two generator rivals](clocks.md), [hashes](clocks.sha256) | [3fb8947 local](https://github.com/prabhatg/no-time-physics/commit/214c708323442a8012a432f1e1e377a510db8eee) |

## Methods and data

[Model](model.py) emits integer graph tables, first the site and edge counts, then the X and Z coefficients and signed triples. [Propagator](wave.cpp) uses real Chebyshev recursion on the two real starting vectors. The row bound is the maximum absolute diagonal plus the sum of absolute transverse coefficients. Expand the exponential with Bessel coefficients. A second implementation evaluates cosine quadrature at 2,048 nodes for both linear and quadratic spectral functions. A separate dense Kronecker assembly diagonalizes the nine-spin test. Agreement is below $1.2\times10^{-15}$ there. The full larger-radius expansion changes any baseline output by less than $10^{-13}$. These are numerical cross-checks, not rigorous error enclosures.

- [Joint](joint.csv), [refinement](refine.csv), [disconnected paths](cut.csv), [pinned flux](pin.csv), [audit](audit.log). Stored wall count measures differing adjacent flux bits. The site and trigger readouts are probabilities. The connected statistic is the mean of X_A times the far projector minus the product of the means. Overlap is set to zero when the endpoint probability product is below $10^{-28}$. Conditional columns use a zero sentinel when acceptance is below $10^{-15}$. The mean volume bit is the mean occupation of sites 4–7. The unheaded small.csv columns are time index, sign, basis index and the real and imaginary amplitudes.
- [B rescaling](split.csv), [quadratic](square.csv), [refinement](square2.csv), [cosine control](direct.csv), [calibration](clocks.log). Energy in each file is the original ledger, including the correction for the generator perturbation. The labels A and B designate Pauli X readouts.
- [Graph certificate](pivots.csv), [atlas](atlas.csv), [shell trajectories](orbits.csv), [light links](pulses.csv), [algebra](brackets.csv), [mobile flavor bases](flavor.csv), [abundances](abundances.csv), [radiation hierarchy](radiation.csv). The [plot](results.svg) uses joint, pin, cut, split, square, pulses and the fine radiation results. [Source](figure.py).
- The archived LAW-0099 profiles and LAW-0102 weak and thermal sources supply constants, rates and inherited inputs. [Extraction](extract.py) takes the original weak-rate functions and starts the network at .16 MeV. The build invokes the [replay driver](reproduce.sh). Do not use the historical standalone weak script in place of that driver.

## Formal audit

[Lean source](Action.lean) and [axiom report](lean.log) cover 14 implications including eliminations, propagation along arbitrary paths, rank counting given a minor, algebra of the calibrated rival, the sign loophole and interface neutrality. Scalars in the Lean arithmetic are integer coordinates. The graph propagation assumes the local row equations. It does not certify the Pauli matrix builder or the general real-valued coefficient derivation. [Z3](checks.smt2) uses real arithmetic and produces [eight exclusions and four witnesses](solver.log). The witnesses are a detached battery with twice the scale, a quadratic map sending 2 to 2.02 while preserving 0 and 1, negative scalar normal weight, and the recoil correction ratio. They correspond to the severed commutant, direct polynomial substitution, the negative branch in the bracket simulation and the independent decimal calculation. No timeouts or unknowns. The spectral solver, shell interface evolution and nuclear rates are outside the proof kernel.
