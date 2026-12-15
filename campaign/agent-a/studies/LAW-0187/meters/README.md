# Reading time and distance from neutral matter

The pair gives a detectable response under a selected continuation. Its equilibrium records do not choose an axis or an arrow. A calibrated spatial reader succeeds at short lag and misses at longer lag. On a separate causal order, a global embedding reaches the two numerical targets on fresh histories after an initial miss. The uncertainty in its return rate still crosses the target.

[Design](design.md) · [Pair addition](addition.md) · [Follow-up](further.md) · [Field scores](reader.log) · [Constituent sizes](separated.log) · [Initial order test](test.log) · [New histories](isolate.log)

## Ensemble and independence

[Generate](generate.py) adapts the common [cell sampler](../prior/cell.py). On a periodic 5⁴ coarse torus use the physical center rule, two equal unit-charge complex flavors at m=.1 and h=.25 and Wilson U(1) at β=2 on 10⁴ fine sites. Average shortest transports to each face center before taking the squared norm there. At fixed links write G for the inverse scalar matrix. Integrate both flavors, then weight each field by det(G)². All field tests here use those same records. The independent random streams start cold and hot, with 60 Wilson sweeps for warmup, then 96 measurements separated by three sweeps. Free eigenvalues and random local gauge covariance are checked in code. This uses the same action as the main test on a smaller equal-extent volume.

Weight ESS is 87.55 and 81.77 per start, falling to 125.58 combined. Plaquettes .86508 versus .86077, and mixed lag contrasts .00325 versus .00309, warn of substantial preparation dependence. Neither start establishes equilibrium. Retain both and use pooled entries as diagnostics only. Parentheses give linearized ratio errors using the largest standard error from blocks of 4, 8 or 16 fields. Blocks never cross a start. The errors ignore between-preparation systematics and are pointwise. The absence of a sign in the equilibrium law below follows from symmetry.

## Time

### A pair as an intrinsic tag

At site i define O=φ₁†φ₂. A neutral tag requires **both** intensities above one. Measure the conditional excess of |O|² at i±k over the unconditional ensemble reference, averaging uniformly over i. For a one-flavor control, require one intensity and observe that intensity alone. With gᵢ=Gᵢᵢ and cᵢⱼ=|Gᵢⱼ|², conditional Gaussian regression and the exponential intensity tail give

$$
p_i=e^{-1/g_i},\qquad b_{ij}=g_j+c_{ij}/g_i^2,\qquad
J_{ij}^{(q)}=\frac{\langle p_i^q b_{ij}^q\rangle}{\langle p_i^q\rangle}-\langle g_j^q\rangle .
$$

Here q counts flavors (1 or 2). The mean tagged intensity at i is gᵢ+1, and conditional independence multiplies the two regressions before the gauge average. In [reader.log](reader.log), single and pairtag rows give lag, axis, forward, reverse and forward minus reverse.

* Pair tag rates .09253 and .09201. Excess is .00751–.00794 at one step and .000091–.000148 at two. A high record predicts a lower excess further away on **both sides**.
* A planned three-error check fails. Hot axis 2, lag one gives +2.42×10⁻⁷ ±6.39×10⁻⁸. The cold value is +1.75×10⁻⁸ ±1.66×10⁻⁸. The single-flavor control also flags the hot direction. Axis contrasts split by more than three nominal errors in some records. These departures need longer mixing and sector checks before an equilibrium interpretation.
* Reflection about the marked site, reversing links as required, maps every forward record to one of the same weight with the backward readout. The denominator and marker are unchanged. The population difference vanishes. In fact for a uniformly hidden choice between the two orientations, the full reflected experiment has identical law, giving optimal identification probability 1/2. Equal extents and axis permutations give 1/4 for a similarly hidden axis. External preparation, memory gradients or an oriented intervention change the experiment. The marker is a Euclidean statistic. No self-running sequence of records follows from it.

### Active experiment

For the Hermitian quadrature (O+O†)/√2 the autocorrelation at fixed links is cᵢⱼ. For one density it is cᵢⱼ+gᵢgⱼ. Use the full autocorrelation in the thermal bound. Any constant subtraction cancels in C₁−C₂. For a physical thermal transfer with period 5 use the [positive spectral argument](../../LAW-0186/meters/README.md), x=exp(−E),

$$
K_j=\frac{x^j+x^{5-j}}{1+x^5},\qquad
K_1-K_2=\frac{x(1-x)(1-x^2)}{1+x^5},\qquad
2(C_1-C_2)\le\int_0^\infty e^{-t}R(t)\,dt\le C_0 .
$$

A positive equal-time contact from a null sector can enlarge the upper allowance. This uses the projected autocorrelation at positive lags. All starts, axes and channels give a lower estimate above .006 even subtracting three nominal errors from the lag difference. Those estimates rely on identifying the sampled moments with those of the positive transfer. They are conditional on an intervention with a unit-rate delay distribution. No exponential form is assumed for the propagator.

If two labels one step apart lie on a common spatial slice, the invariant multiplication operators commute. If the physical slice representation retains this commutation, their instantaneous commutator vanishes. Gauge projection respects invariant operators. An additional compression by null directions would need a separate check. An integrated temporal self-response and an equal-time commutator are different protocols. A positive average does **not** certify a nonzero impulse at exactly one step. [The reader](reader.py) explicitly fits positive atoms at E=0,.02,…,16 to the three measured moments along axis 3. For pooled mixed data the same moments admit R(1)≈−1.411 or +.820 with R(t)=2∫tanh(5E/2)sin(Et) dw and Cⱼ=∫Kⱼ dw. Each atom list is energy@weight, moment residual below 10⁻⁷. These are alternative positive moment models. Recovering other correlators or a local Hamiltonian could constrain them. An active time axis still requires apparatus and a continuation. A preassigned time with matching statistics survives.

## Distance

### Blind decoding of the equal-axes incidence graph

Use only shuffled neutral matrices. Mixed channel C=⟨c⟩, density channel C=⟨c⟩+Cov(g,g), standardized by the square roots of the two variances. There is no translation averaging here. Connect each point to the eight strongest other entries. In the separate precision test take an entrywise square root, veto nonpositive entries or nonpositive spectrum of the root matrix, then take its matrix inverse and choose the eight smallest off-diagonal entries. This heuristic discards gauge phases.

Match opposite edges around elementary squares and collinear neighbors through vertices. Removing one color leaves layers whose quotient is a cycle. Sum the squared shortest cycle offsets over four colors. This uses the [previous decoder](../../LAW-0186/meters/geometry.py). Side five avoids opposite-neighbor ambiguity on four-cycles. Orthogonal equal axes and the dimension are model inputs. Cartesian distances here differ from shortest edge-path counts on diagonals.

* Each complete start in each channel recovers all 2,500 undirected edges and all 390,625 ordered squared distances directly. The mixed inverse also succeeds. Density inverse vetoes both.
* On the first hot field direct recovery misses 3 of 5,000 directed edges and rejects the graph. The inverse succeeds on that field. The first cold field succeeds both ways.
* These are exact conditional scalar contractions on sampled links. A noisy single realization of the matter fields has not passed this test. The pooled direct mixed gap between ranks eight and nine is at least .00355. Uniform entry errors below half that preserve the ordering across this boundary.

### Can pair size supply a ruler?

[The initial test](reader.py) uses the equal-slice mixed exchange profile ⟨cᵢⱼ⟩, normalized over receiver sites including the source. The RMS exchange radius is .2241–.2443 coarse units over starts and axes. For a profile P, calibrate the means u and v on the one- and two-step axial shells. Read d̂=1+log(u/P)/log(u/v) for noncoincidence and zero at coincidence. Compare every off-axis displacement against the incidence lengths. Relative RMS is 4.69–7.41%, absolute RMS .136–.227. This measures movement of a local composite, so it is insufficient by itself to identify its internal size.

[The follow-up](separated.py) explicitly separates the constituents. Prepare a local mixed source at i, sink a bilocal pair at y and y+r on slice j, joined by a unitary transporter. At fixed links the amplitude is a product of two propagators and a phase. Squaring **before** averaging gives a gauge-invariant conditional intensity. Sum over center position and average sources,

$$
P_j(r)\propto\left\langle\sum_{y\in\text{slice }j} c_{iy} c_{i,y+r}\right\rangle,\qquad
R_j^2=\sum_r P_j(r)d(r)^2,\quad \sum_r P_j(r)=1.
$$

Apply the same calibration separately for each lag, axis and start. The test contains all 112 off-axis vectors per slice. [Columns](separated.log) give start, axis, lag, P(0), graph RMS radius, inferred radius, unweighted absolute RMS error, relative RMS error and maximum absolute relative error. Ranges omit pooling.

| Euclidean lag | Radius from graph | Inferred radius | RMS absolute error | RMS relative error |
|---|---|---|---|---|
| 0 | .317–.345 | .320–.349 | .095–.204 | 3.24–6.69% |
| 1 | 1.396–1.536 | 1.473–1.612 | .133–.243 | 5.93–9.01% |
| 2 | 1.949–2.170 | 2.123–2.363 | .263–.374 | 9.77–12.86% |

The later ruler fails a universal 10% requirement. Its shape changes even with recalibration. This conditional norm admits incoherent broadening and thermal images. It is neither a demonstrated bound-state wavefunction nor an absolute standard. The calibration explicitly consumes two incidence lengths. An unused shear with off-diagonal .5 preserves axis steps and assigns squared lengths 3 and 1 to two unit diagonals where the graph gives 2. Matter coupled to that shear would require a new dynamical comparison.

## Separate causal-order experiment

No field configuration is assigned to this rival. The [shared sampler](../common.py) supplies a flat Poisson diamond in 3+1, nominal count 2,048, and a strict order. Hide coordinates, shuffle labels and draw 64 uniform incomparable pairs per history, with replacement between draws. The [reader](latent.py) sees only the relation. Counts and the assumed flat preparation set the scale in units of tip duration. The optimizing iteration number plays no physical role.

1. In centered units let a and b be the square roots of the past and future fractions (half-count smoothing). Their continuum values are (½±t)²−r². Initialize t=(a−b)/2 and r²=¼+t²−(a+b)/2 with a small floor.
2. Remove means in coarse time-radius bins on both sides of the symmetric comparability matrix. Take the top three algebraic eigenvectors and normalize each point's row for a direction. Vanishing rows get deterministic pseudorandom directions. This is an initialization heuristic.
3. On **every** pair penalize the squared positive part of spatial separation minus oriented time separation plus a margin for a relation. For an incomparable pair exchange those separations and take absolute time. Also penalize |t|+r above ½ minus the margin. Use [explicit gradients](cone.cpp), L-BFGS and successively smaller margins .01, .002, .0005 and quadratic penalties .1, .01, .0003 anchoring each coordinate to its initialization. No global optimum or exact embedding is claimed. Estimate the square root of the positive part of spatial distance squared minus time separation squared.
4. Use the [LAW-0186 veto](../../LAW-0186/meters/README.md) against near-null risk. For each possible time ordering demand an incidence contradicting the corresponding past/future inclusion. The first test retained isolated points whenever the opposite endpoint supplied both witnesses. Their direction can be indeterminate even then.

| Histories | Rule | Returned | Median absolute relative | RMS relative | RMS in tip units |
|---|---|---|---|---|---|
| [0–3 controls](controls.log) | Inclusion | 240/256 | 2.55% | 13.86% | .03018 |
| [48–71](test.log) | Inclusion | 1,411/1,536 | 3.26% | 10.86% | .03563 |
| [72–119](isolate.log) | Inclusion and nonisolated | 2,794/3,072 | 2.84% | 5.80% | .02191 |

The first test misses precision. The three largest returned errors included isolates. After inspecting degree cutoffs, [freeze](further.md) a follow-up rejecting either endpoint of degree zero and clipping estimates to one. Isolates have zero rows and columns. Permuting them preserves the entire observation. These marks have no directional incidence. On **fresh histories** the point estimates pass the 90% return and 10% relative RMS gates. Resampling 48 whole histories 5,000 times gives marginal percentile intervals 89.97–91.93% and 5.16–6.48%. The return margin remains unresolved. The largest returned relative error is 83.85%. Ignoring both vetoes yields 10.93% empirical RMS and risks the divergent near-null tail. Log rows 0–3 are initialization and the three stages. Columns after stage give median absolute relative, RMS relative, RMS absolute, maximum absolute relative over returns, then RMS relative and minimum estimate over all marks.

**Metric foil.** Let time now run from 0 to 1 in the diamond. Change both radial null coordinates z=t±r by the same increasing map 2z/(1+z), preserving angles and tips. With D=(1+t)²−r² the new coordinates are t′=2−2(1+t)/D, x′=2x/D. The squared Minkowski interval multiplies by 4/(DᵢDⱼ). This preserves causal incidence and orientation continuously from the identity (use (1+a)z/(1+az), 0≤a≤1). Opposite points at t=¼ and radius ⅛ have their distance multiplied by 128/99. The transformed process has inhomogeneous density. Uniform sprinkling and a specified flat diamond constrain this ambiguity. An order alone cannot, and a fundamental metric with the same record law remains viable.

## Replay

Run `bash replay.sh` with Lean 4.19, g++, Python, NumPy, SciPy and z3-solver. The script regenerates temporary binary arrays (about 575 MB), verifies digests and compares logs. An optional first argument supplies an existing directory of 0.bin and 1.bin. Each contains 96 little-endian double rows of log determinant of the scalar matrix, plaquette, the 625 diagonal propagators and 625² row-major squared moduli. Pair digests cover regenerated rows at nine significant digits. Floating-point digests depend on library versions and machine. Design files reflect the sequence here, without an external timestamp.

[Lean](Tests.lean) checks eight algebraic and logical reductions including invariance under permutations of isolated points. [Z3](guard.py) checks thermal, regression, reflection and conformal inequalities and explicit rivals. They do not certify field sampling, spectral reconstruction, optimizer convergence, statistical coverage or emergence.
