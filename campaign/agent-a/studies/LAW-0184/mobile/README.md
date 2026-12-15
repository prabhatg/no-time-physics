# Wall-free mobile charge with the sea included

[Initial freeze](../protocol.md) · [extra smooth starts](extension.md) · [carrier perturbation](perturb.md) · [primary results](score.log) · [paired test](paired.log) · [calibration scan](screening.log)

## Why the representation changes

Use a 4³×8 Euclidean box. In x, continuing across the seam conjugates the compact gauge link and exchanges particle and antiparticle. The other spatial directions are periodic and fermions are antiperiodic in Euclidean time. In the original integer-flux theory a spatial sum of Gauss laws makes the total charge twice the flux through the conjugating seam. A lone odd unit is absent. We therefore use fundamental half units U=exp(iA) with a physical unit carrier hopping by U². This is a different global completion, following the construction in [Lucini et al., §6 and appendix D](https://arxiv.org/abs/1509.01636). See the [independent transfer proof and counterexample](../transfer/README.md).

Write b₀=cosh(8 asinh(x/2)), with x the **parent** square mass label. Use a half-unit square with b=1+(b₀−1)/4, action log[2(b−cos φ)] and the twisted oriented curl φ of A. The Hessian for physical flux 2φ is 1/(b₀−1). The actual square masses are .0535421 and .0334698. Matching the bare Hessian does not match odd flux costs, all nonlinear terms or measured strengths. The heavy square variables circulate on single faces, with no independent inter-face particle speed.

Use one Wilson fermion with r=1 and m=.1. In the doubled charge basis the forward transport is diag(exp(2iA),exp(−2iA)) followed by the exchange matrix on a wrapping x link. The backward hop is the adjoint. All four axes have hopping projectors (1∓γᵢ)/2 and the diagonal is 4.1. The statistical weight adds half the log determinant of this doubled operator. Its Wilson real part is bounded below by the positive mass. The Pfaffian sign is fixed by continuity from zero hopping. [Solver](solve.py) uses a checkerboard Schur complement, LU and solves for every time source and both spin projectors, plus an eight-column point source. [Checks](checks.log) compare a direct small determinant, inverse residuals, arbitrary local gauge transformations, the closed curl, the winding dressing and analytic free energies.

For each site z the product W of N=4 successive positive x links transforms by g(z)², since the image gauge factor is g(z)*. Project the doublet onto (W,±W*)/√2 with momentum phases. The zero mode is even, odd x momenta are (2j+1)π/N. These are gauge-invariant charged dressings, with seam charge defined modulo conjugation. Take the real temporal spin trace with γₜ and average antiperiodic forward and reflected lags. The connected neutral control is half the squared Frobenius norm of the propagator from one point, spin and charge summed at the sink and reflection averaged. It omits disconnected terms.

Pair the charge with the magnetic harmonics sin(2φ), 2sin φ in the three spatial planes. Fourier transform with spatial normalization 1/√Vₛ. Sum the real cross-products over planes and average over source time, dividing by twice the lattice spatial momentum squared. The recorded matrix includes the symmetric cross term. The first harmonic provides the quoted energy. Use E=acosh[(C(t−1)+C(t+1))/(2C(t))]. The matrix and adjacent windows remain available. These effective energies avoid a global exponential fit and do not isolate poles.

## Outcomes

The first momentum is (π/4,0,0), the mixed pair adds π/2 along y or z, and the last is (3π/4,0,0). Compare R=√(Echarge²−Erest²)/Efield. Rest uses an even sector and the moving modes are odd. Even a free carrier does not give R=1 here.

| x and center | Rest | Odd axial | Mixed y / z | Axial R | Mixed R | High axial R |
|---|---:|---:|---:|---:|---:|---:|
| Free | .09531 | .67266 | 1.13681 / 1.13681 | .89042 | .76978 | .66395 |
| .10652, 2 | .16758 | .69405 | 1.16279 / 1.16193 | .979 ± .104 | .822 ± .104 | .495 ± .130 |
| .10652, 3 | .16333 | .69111 | 1.16043 / 1.16060 | 1.020 ± .237 | .603 ± .349 | unresolved |
| .0668, 2 | .12409 | .68023 | 1.14658 / 1.14598 | .889 ± .080 | .829 ± .138 | .493 ± .200 |
| .0668, 3 | .12180 | .67883 | 1.14562 / 1.14570 | 1.074 ± .189 | .638 ± .206 | .471 ± .370 |

At .10652 center two the three even axial energies at equal |p| are 1.01443, 1.01154 and 1.01138. All distinguish the rest signal. The seam direction differs slightly from the others. The neutral estimates change from 1.219 to .614 across windows. Replacing the free bare rest by the measured rest in the Wilson dispersion leaves charge residuals .00622, .00868 and .00846 at center two. Neither identically free propagation nor one-percent equality passes. The earlier film's .80645 split is a benchmark at different boundary and momenta, not an exact prediction here.

**Change only matter motion along y.** With hopping h and Wilson diagonal 3.1+h, recompute the inverse and sea weight on the same 72 smooth fields at x=.10652. Raising h from .8 to 1.2 changes E(y)−E(z) by .25549 ± .00032 on the even axes and .19673 ± .00057 on the odd mixed modes. The paired magnetic change on the latter is .01060 ± .02469. At center three the carrier changes persist, but some magnetic jackknife replicates have invalid energies. This resolves sensitivity to an explicit species perturbation. No conclusion about its ultimate flow follows.

## Sampling limits, force and a switch of calibration

Each stream uses 10,000 warmup link sweeps then 48 fields separated by 20 sweeps. Proposal density is the pure compact measure. Each observable is reweighted with the full Pfaffian before ratios. Starts 10,30,40 and 20,50,60 are independent smooth seeds. The onset of cooling traps in the first hot starts prompted the additional seeds. The table pools the smooth starts only. Jackknife errors use the larger of lengths 6 and 12, with invalid estimates retained as nan. Random flat sign sheets leave the carrier links invariant. They do not remove defects or guarantee mixing.

| x | Smooth / hot mean cosine | Smooth / hot defect density | Smooth / hot inverse strength one x step |
|---|---:|---:|---:|
|.10652|.98640 / .95036|0 / .01916|56.76 ± 1.11 / 52.25 ± 2.22|
|.0668|.99472 / .94807|0 / .02503|147.61 ± 2.47 / 133.48 ± 3.54|

The effective sample size above 143/144 on both smooth ensembles only establishes weight overlap there. Defects count absolute twisted integer curls of principal face angles per elementary cube. The discrepancy between starts vetoes any unrestricted equilibrium calibration.

For physical unit charges compute V=−log⟨cos[2(P(0)−P(r))]⟩/8 with temporal phase P=ΣAₜ and a conjugate image beyond the seam. Compare to 4π[G(0)−G(r)]/V using the static lattice Green function with antiperiodic x and periodic y,z. This is work relative to coincident probes. In order x, y, 2x, 2y, x+y, 2x+y the smooth inverse strengths at .10652 are 56.76, 58.13, 54.63, 59.13, 56.85, 54.34. At .0668 they are 147.61, 150.10, 148.94, 151.45, 149.88, 150.10. There are no conducting walls, but strong finite images remain. The lagged loop tags in score.log are Euclidean autocorrelations at lags 0–2 for physical charges one and two, not real-time visibilities.

The [original periodic scan](screening.log) is distinct. Zforce rises from 2.45, 2.32, 2.56, 2.62, 2.84 at x=.0668,.08,.10652,.14,.17 to 3.44 at .20 and 5.32 at .215. At .23 the ratio is unusable. At .20 and .215, stiffness versus defect density in 32-row blocks correlates at −.614 and −.874. The short-force difference correlations are about zero and +.235. This is consistent with defects reducing stiffness. It does not identify monopoles as the sole cause. Even streams without observed defects have Z above two. The proposed .215 location is not a derived transition and .0668 remains a fit.

## Records

Tag rows contain log Pfaffian, eight momentum channels in picks order × four charged lags, then five connected neutral lags. Var files use the same columns. Binary fields and warmup logs regenerate from generate.sh then extra.sh. Replaying --full recomputes all 384 original and 144 perturbed fermion solves. The geometry study uses the very same binary fields and weights.
