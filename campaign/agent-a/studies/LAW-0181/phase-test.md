# Is there a phase in which a photon can propagate?

**Finite-size evidence favors a Coulomb-like regime at m=.1 in the face system. The full thermodynamic phase is unresolved.** At m=.4 the same compact system shows a dense population of magnetic defects and stiffness consistent with zero. The exact [finite-volume motion](square.md) would survive in either regime. No bulk speed is inferred from a local oscillation.

The transition near β≈1.01 cited in [B #396](https://github.com/prabhatg/no-time-physics/pull/396) is a benchmark for the **pure Wilson cosine action**. Our logarithmic action and the extra mobile determinant differ. Even for pure faces the quadratic curvature and flux stiffness differ appreciably. For background see Vettorazzo and de Forcrand on [four-dimensional flux sectors and the helicity modulus](https://arxiv.org/abs/hep-lat/0311006) and Brandt, Lohmayer and Wettig on [auxiliary bosons and induced gauge actions](https://arxiv.org/abs/1609.06466). We use a known class of induced actions. The specific transfer, single-inventory tests and rival comparisons are the subject here.

## Compact sampling

Use [Metropolis sweeps](compact.cpp) of periodic links with local proposals symmetric on the circle for $s(\theta)=\log(\cosh a-\cos\theta)$. Each change touches six plaquettes. Time is a fourth lattice axis here. A sweep is a numerical sampling operation, never a clock tick. For side L and $V=L^4$ spread a flux Φ over a given orientation as $\theta\mapsto\theta+\Phi/L^2$. At zero the curvature of minus log partition function is
$$
 h=V^{-1}\left\langle\sum s''-\left(\sum s'\right)^2\right\rangle .
$$
Reflection gives zero mean first derivative in equilibrium. Average the six orientations. With fermions this twists only the face part, a defined response rather than an order parameter for every possible action. Count absolute magnetic current per elementary cube by the integer sum of oriented principal fluxes divided by $2\pi$. Measure also the xy sine loop at momentum $(2\pi/L,0,0)$, summed over space on each time slice. C(j) is its real Euclidean correlation at separation j averaged over time origins and divided by spatial volume.

L=3,4,6 use 1,200 warm-up and 2,400 production sweeps each, recording every fourth. L=8 uses 800 and 1,600. Split retained observations into twenty contiguous blocks for standard errors. Fixed 64-bit seeds depend on start, side and mass. [Numbers, both starts and block errors](sample.log). These errors need not cover long autocorrelations, including topology.

| m | L | h from zero links | h from random links | mean absolute magnetic current, zero start |
|---|---:|---:|---:|---:|
| .1 | 3 | 5.030 | 5.132 | 0 |
| .1 | 4 | 4.994 | 5.042 | 0 |
| .1 | 6 | 4.973 | **−129.704** | 0 |
| .1 | 8 | 4.965 | 4.997 | 0 |
| .4 | 3 | −.0024 | .0022 | .3680 |
| .4 | 4 | .0032 | .0041 | .3689 |
| .4 | 6 | −.0002 | −.0030 | .3700 |
| .4 | 8 | −.0034 | −.0044 | .3695 |

**A trapped trajectory.** At L=6 the exceptional run stayed in one sector with squared global flux one. It does not sample the assumed equilibrium cancellation. In a [follow-up](sector.md), add a signed unit of uniform flux in a random orientation with the seam link correction required by periodicity and accept by the full change in face action. Starting these moves 400 sweeps before recording, after the same first 800 warm-up sweeps, one move changed the flux to zero. The estimate became 4.95446 ± .0188 against 4.97273 ± .0206 from the zero start. Enabling such moves from the outset gave 5.00341 ± .0183 with no accepted winding changes. [Follow-up data](sector.log). This resolves the discrepancy in the sampled sector. It does not demonstrate repeated tunneling or correct relative sector weights. Zero observed defects is not a theorem about monopoles.

**Mobile reweighting.** Insert the full Wilson determinant by direct complex factorization, including antiperiodic time. At m=.1 the first 40 configurations per volume (20 per start) have effective sizes 4.95 and 11.84 on sides 3 and 4. The first L=4 result even gives C(2)>C(1). No pole fit. On L=4 repeat with 200 configurations, winding proposals and independent uniform flat holonomy offsets on the saved configurations, leaving all plaquette angles unchanged. Reweight by the exact matrix determinant relative to the pure-face measure. Effective size is 33.61, maximum normalized weight .111. The sample gives h=4.958 ± .093 and C(0,1,2)=(.10855,.03035,.01953), with individual errors (.00788,.00729,.00715). Errors are delete-one jackknife estimates under independent sampling, omitting autocorrelation and sector systematics. These are small boxes at finite temperature. The signal has neither the time range nor the precision for an interacting pole extraction. The compact theory with fundamental charges can also screen an external string by pair creation. The data cannot distinguish eventual confinement, string breaking and a true asymptotic Coulomb potential. We found no neutral binding energy in the full three-dimensional spectrum. Patch gaps involve static supports.

## Response around the flat sector

For the primary model at .1 the plaquette curvature is 12.34506862. The independently calculated mobile contribution is .04229090343. These give $\beta_{\rm quad}=12.38735952$. The implied Gaussian potential coefficient $1/(4\pi\beta_{\rm quad})=.00642409$ differs substantially from the illustrative .0160 obtained by replacing β with a stiffness near 5. The latter is a proxy, without an independent static-force calibration of the full theory. A quadratic *noncompact* action with fixed β has no winding defects and gives exactly that input β as stiffness on a fixed zero-flux background. Dropping compactness changes the model. Likewise the 1.01 threshold cannot be applied to either the mobile contribution alone or the sum.

**Spin trace.** Set $d=(\sin k_\mu,m+\sum_\mu(1-\cos k_\mu))$ for four momenta, $R=d^2$, $v=\partial_x d$, with ± denoting $k\pm q\hat y/2$. Multiplying by γ₅ converts the Wilson matrix to a five-component Clifford vector up to a fixed convention. Differentiating minus log determinant twice gives
$$
 K(q)=4\left\langle\frac{2(v\cdot d_+)(v\cdot d_-)-d_+\cdot d_-}{R_+R_-}
 -\frac{d\cdot\partial_x^2d}{R}\right\rangle .
$$
The current vertex has $v^2=1$ and depends only on x momentum. At zero this is the integral of $-2\partial_x^2\log R$. The [analytic derivative](hessian.py) expands the integrand to second order, checking the secant at q/m=.25 and .125 and cancelling its leading squared-step error. At .1 the extrapolated value .042290733 differs by $1.71\,10^{-7}$ from the derivative. [Graded integration](hessian.log) gives Ward residual below $10^{-10}$ on all three .1 grids. [Independent integration by parts](gravity/count.log) gives .042290903449. The equality of temporal and spatial curvature follows by permuting axes in the infinite-volume integral. Neither coefficient is a second fitted coupling.

## Speed test, conditional on the indicated approximation

A local analytic quadratic inverse in an unbroken hypercubic vacuum has equal diagonal coefficients at order two by reflections and axis permutations. For a gauge field the Ward identity leaves a common multiple of $k^2\delta_{\mu\nu}-k_\mu k_\nu$. For a spinor the invariant first derivative is a common multiple of $\gamma_\mu k_\mu$ with the usual parity and spin action. If the relevant singularities are gapless, have nonzero weight and admit that expansion, continuation of the leading terms gives **one speed in lattice units**. This is a conditional symmetry argument. It leaves open mass renormalization, confinement, nonanalytic charged thresholds, higher derivatives and the conversion of a temporal layer to a physical length. Axis equivalence was imposed. Breaking it allows unequal slopes without violating charge conservation.

In the quadratic noncompact rival, after fixing the zero harmonic, write $d_i'=4\sin^2(k_i/2)$ and $Q^2=\sum_i d_i'$. The transverse propagator is $[\beta(4\sin^2(p_0/2)+Q^2)]^{-1}$. Its time coefficients are $\exp(-w|n|)/(2\beta\sinh w)$ with $w=2\operatorname{asinh}(Q/2)$. Thus the retarded xy-loop response to the conjugate impulse is
$$
 R(k,t)=\Theta(t)\frac{d'_x+d'_y}{\beta\sinh w}\sin(wt).
$$
This has a positive residue in the spectral measure and poles at ±w with retarded prescription. For a free Wilson probe let $M=m+Q^2/2$. The one-particle threshold in that flat background satisfies
$$
 4\sinh^2(E/2)=\frac{M^2+\sum_i\sin^2 k_i}{1+M},\qquad h=E(0)=\log(1+m).
$$
Compare $\sqrt{E^2-h^2}/w$ at matched momenta before taking limits. These are free dispersion checks, not momentum-resolved charged and photon poles of the interacting compact system. The zero-momentum massive group velocity vanishes.

| m=.1, nonzero components 2π/L | Photon w | Carrier E | Ratio | Photon group | Carrier group |
|---|---:|---:|---:|---:|---:|
| L=16 axis | .387747 | .386044 | .964788 | .962637 | .842465 |
| L=16 body diagonal | .663571 | .631266 | .940411 | .929172 | .774555 |
| L=256 axis | .024542 | .098401 | .997041 | .999849 | .247833 |
| L=256 body diagonal | .042507 | .104306 | .996905 | .999699 | .404659 |

[All three directions and six masses](dispersion.log). At fixed .1 the limiting ratio is .99717682, passing the 1% alarm but failing exact equality. Its square is $h(1+1/\sinh h)e^{-h}<1$ for h>0. It tends to one in the free massless limit. **There is a cost to this limit.** The common m also controls $1/(\cosh a-1)\sim1/(8m^2)$. In the same flat approximation the fine-structure coefficient goes to zero like $2m^2/\pi$. Exact m=0 is singular for the face integral. This limit cannot establish a finite-strength unified theory.

The ratio approaches its low-momentum value from below on the primary grids. This is cutoff dispersion, not a dynamical beta function. [Charging-gap tests](charging/README.md) show how a second postulate produces a tunable crossing, and [thermal controls](thermal/README.md) break the identification of a common leading slope with finite-scale agreement.

## Receiver failure

The [receiver](light.py) differentiates R in real time and averages two adjacent x slabs at offsets 6,7 or 7,8 over centered odd transverse squares. Its Fourier mask is the transverse average of phases times $\cos(k_x/2)\cos((x+.5)k_x)$. The vacuum derivative variance uses $(d'_x+d'_y)w^2/(2\beta\sinh w)$ and the squared averaging amplitude, plus .01 electronics variance. The flat curvature including the mobile field is extended to all k as a sensitivity control. At side 64 with 50 loops starting at x=6 this gives an early peak $3.23\,10^{-6}$ through 2 and a delayed .000371 at 12. RMS .10553 implies $1.11\,10^{12}$ independent preparations for a single standard error of $10^{-7}$ with known reference. [All 16 cases](light.log) fail both gates. Early samples alone exceed tolerance. The additional continuous envelope uses degree-eight Bernstein interpolation on .25 panels and the ninth derivative bound on each cosine. These are synthetic apparatus assumptions. No compact real-time bulk response or experimental noise measurement is inferred from this failure.
