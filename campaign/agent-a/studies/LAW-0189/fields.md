# A dynamical two-flavor challenge

## Target and sampling

Use the positive local [LAW-0187 face construction](../LAW-0187/mobile/README.md), retaining its normalization, enlarged-state reflection argument and restrictions. Two complex charge-one flavors live at corners on a periodic $L^3\times16$ coarse box. The Wilson action uses the half spacing. At every nonempty k-face center put a two-flavor auxiliary $\chi_f$ with $w_k=6h\,2^k/81$, $h=.25$, $m=.1$. With uniform mean over its corners and all shortest paths from corner to center,

$$
 S=\beta\sum_\square(1-\Re U_\square)+m^2\sum_v\|\phi_v\|^2+
 \sum_f w_k\,{\rm mean}_{v,\gamma}\|\chi_f-U_\gamma\phi_v\|^2.
$$

Integrate each center with measure $w_k d^2\chi/\pi$ per component. Write $(A\phi)_f=\sqrt{w_k}\,{\rm mean}_{v,\gamma} U_\gamma\phi_v$. Then $H=(m^2+6h\,80/81)I-A^\dagger A\ge m^2 I$ by convexity and counting corner incidences. Integrating both flavors weights links by $(\det H)^{-2}$ times the Wilson factor. The centers split each slab into reflected halves with a common midpoint, giving a positive transfer on enlarged states. This does not imply positivity for a nonlocal compensating line.

[Sampler](generate.cpp) uses the [same exact conditional kernels](base/box.h) for centers and corners, alternating local Metropolis and overrelaxation for links. Every fourth sweep retain the earlier signed unit flux proposal and add a harmonic move after discarding the centers. At fixed corners choose one axis and multiply every forward fine link on it by $\exp(i a/(2L_j))$ with uniform $a\in[-1.2,1.2]$. All plaquettes are unchanged. The proposal and its inverse have equal density and unit Jacobian. Accept with $\min(1,\exp[-\Delta(\phi^\dagger H\phi)])$ then resample centers at the next sweep. This moves flat connections without necessarily changing flux sectors. The composition preserves the target in exact arithmetic. It does not guarantee mixing.

Seeds distinguish β, L and start. The projection origin sequence is reused across streams at fixed size. Discard 192 sweeps, save every fourth, ordered and random starts separately. β=2 and 4 at L=4,6,8, respectively 96,96,64 saved fields **per start and coupling**. Bare mass, action weights, spatial and temporal scales are inputs. No line of constant renormalized physics is inferred by varying L or β.

## Measurements

The [reader](read.cpp) starts a compact Coulomb relaxation from a covariant spatial tree on every slice. Given the resulting phase g, a wave w is $\bar g e^{i\mathbf p\cdot\mathbf x}/\sqrt{L^3}$. Put $X_p(t)=w_{p,t}^\dagger H^{-1}w_{p,0}$ relative to the chosen origin. The temporal phase z multiplies the phases of slice sums of $g_i U_{i,4}^{(2)}\bar g_{i+\hat4}$ along the interval. Here the superscript denotes two half links. Each sum must be nonzero. The residual gauge phase cancels in the measured combinations

$$
 P_0=\langle |X_0|^2\rangle,\quad
 P_{2p}=\Re\langle\bar X_{-p} X_p\rangle,\quad
 D_p=\Re\langle z(X_{-p}+X_p)/2\rangle,\quad
 O_p=\Re\langle\bar X_0(X_{-p}+X_p)/2\rangle.
$$

Distinct flavors remove annihilation. The neutral operator injects nominal momentum $2p$ with two moving legs. The odd partition O has a stationary momentum label on one leg. Dressing copies, random root and nontrivial global sectors can affect overlaps. D is a compensated reading. An isolated net charge in the periodic physical Hilbert space is not inferred.

Mode 0 uses periodic legs. Mode 1 averages periodic and antiperiodic legs, correcting temporal seam crossings **before** pairing, eliminating odd winding on each leg. Sea unchanged. For the half partition apply a common π valence twist on each active spatial cycle and keep g fixed. The wave labels −1 and 0 then give ±1/2 in units of the fundamental momentum. Subtract the original untwisted rest reading. This comparison changes sector and is a diagnostic. Mode 2 adds .125 times the spatial covariant nearest-neighbor Laplacian to H only for the periodic valence reads, increasing its free leading spatial coefficient from .25 to .375. No half partition is measured for mode 2. A matched error uses the same deletions in nominal and tilted data.

The magnetic probes use imaginary plaquettes at their fine midpoints. For a ray in the ab plane with sign s on its second component take $F_{ab}$ and $(F_{ac}+sF_{bc})/\sqrt2$ with c the other spatial direction. For an axial ray use $F_{ab},F_{ac}$. Average over fine origins in time and cubic rotations. On axial rays the rotation averages coincide. These are correlated channels. The operators do not establish a gapless pole by themselves.

At zero field the spatial factor is $B=\prod_i(2+\cos p_i)/3$. The transfer energy obeys $\cosh E=1+2[m^2+1.5(1-B)+4a\sum_i\sin^2(p_i/2)]/B$ with a=0 or .125. The line at lag t is
$(e^{-Et}+e^{-E(T-t)})/[.5B\sinh E(1-e^{-ET})]$ with T doubled for the seam average. The fine quadratic photon gives $E_\gamma=4\,{\rm asinh}(\sqrt r\sin(\pi n/(2L)))$ for r active axes and harmonic n. Its curvature is reported beside the measured speeds without subtracting or fitting it.

## Files and scoring

Each stream is β-L-start. The .obs columns give sweep, local acceptance, mean plaquette, quadratic action per complex corner variable, proposed flux cost, accepted signed flux axis or zero, accepted harmonic axis or zero, harmonic angle and six oriented flux averages in lexicographic order. Each .check gives the maximum absolute response to random rephasing of the first interacting field, including all channels. Recomputed CG squared residual must be below $10^{-18}$.

The .dat rows have 398 columns. Row −1 is the trivial field. After index and relaxation residual come [3 modes, 9 coarse lags, 12 entries] in row-major order. Entries are P0, D0, P200, D100, O100, P220, D110, O110, P100-half, D-half-x, P110-half, D-half-xy. The last four are padding zeros in mode 2. Finally [4 rays, 9 **fine** lags, 2 magnetic channels] use 100,110,200,220. The archived rounded data are the actual scoring inputs.

[Scoring](score.py) uses positive decreasing log ratios at adjacent coarse lags, hence fine offsets 2t and 2t+2 for light. No pole fit. Each matter speed is $\sqrt{E(p)^2-E(0)^2}/|p|$ at its own momentum. Light uses E divided by its momentum, conditional on gaplessness. Early magnetic diagnostics use twice the acosh of $(C_0+C_2)/(2C_1)$ on fine lags. A positive central estimate with an invalid deletion still has no usable uncertainty. Numeric NaNs are preserved.

[All scores](scores.csv) give estimates with suffix _se for jackknife errors. PD means pair divided by dressed, A1 and B1 are the photon speeds at the leg momentum, A2 and B2 at total momentum. H and F denote half-sharing pair and its leg, O the odd partition. Delta and eps use the [drift identity](identification.md). Replica uses off-diagonal blocks. Each gate requires $|\hat r-1|+2s<.01$. The full gate checks PD and both matter speeds against each of the four photon readings. It is necessary for the specified test, insufficient to establish isolation. The early column checks D against both early fundamental photons only. Chronological delete-block jackknife uses blocks of 8, with 4 and 16 for sensitivity. Integrated autocorrelation is a diagnostic sum from 1/2 until the first nonpositive sample correlation with a half-stream cap. Nominal errors exclude neither sector trapping nor thermal or operator bias. The [tilt comparison](control.csv) recomputes the differences jointly. Counts of windows share data, even identical rest or early readings. They are not independent trials.
