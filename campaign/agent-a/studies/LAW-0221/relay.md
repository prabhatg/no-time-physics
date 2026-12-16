# Local intervention and resolution

[Forecast](relay-plan.md) · [Proofs](Shell.lean) · [Arb and Z3](verify.log)

**A.** Consider a real local perturbation to squared mass in the scalar action, −g V(x)|φ|². Differentiating the inverse equation at g=0 gives −G V G, with the perturbation acting at the received site. At zero mass and field this is −L V L. With positive V it has a negative sign in the retarded convention used here. In the layered launch model exact null steps stay in the same layer. Consecutive null arrivals either remain collinear or give a squared chord ≥1/2 by the integer pairing. There is therefore zero signal for a noncollinear gate below that threshold, even with all transition weights changed. The [correlated model](octave.md) can sample that particular two-leg mean exactly, at the expense of different source roles.

## A controlled local approximation on the launch model

Use an incoming shell L_h=1{future, 0<σ<h}/(2πh) on the next unused layer divided by that layer's intensity. The receiving event multiplies by −V and launches a calibrated direct null transmission in its own layer. Sum over all attempted events. The same Palm disintegration as in [launch.md](launch.md) gives exactly −L V L_h in the mean. This is an actual insertion at an intermediate event. A second version takes two successive fresh timelike layers with the same shell on both sides. Its continuum mean is symmetric under exchanging the two tests and reversing time. Using a null launch first and then the shell in a fresh layer gives the opposite single-shell convention. None gives an exact second null transition at nonzero h.

**A/P/C.** In each increment take lab time u∈[0,1], with uniform angular variable. The exact radial measure is u du. In the shell, average r du with r=√max(0,u²−s) over 0<s<h. [Shell.radial, upper and estimate](Shell.lean) prove the pointwise bounds and integrated logarithm. For a unit-bounded integrand that is 1-Lipschitz in each spatial increment at fixed lab times the error per changed step, relative to the full positive one-step mass 1/2, is at most

    2 [ ∫₀^√h u du + ∫_√h^1 h/u du + h ] = h(3−log h).

Indeed u−r≤min(u,h/u) and r(u−r)≤h. The second shell can at most double this error by telescoping, with the two-step reference mass 1/4. This covers V=1 and a clipped linear spatial gradient with no further readout modulation. The signed odd gradient alone integrates to zero by reflection. An unbounded wave number, a sharp interior trigger or conditioning on a vanishing signal requires a different estimate.

The unit-input shell ratio is twice the average over s∈[0,h] of

    ∫_√s^1 √(u²−s) du = [√(1−s)−s log((1+√(1−s))/√s)]/2.

This decreasing function permits outward sums with 1024 cells. Reversal leaves the unit answer unchanged. A positive loss in this ratio makes the negative response smaller in magnitude.

| h | Unit signal lost with one shell | Two-shell Lipschitz error cap | Relative variance floor, one shell |
|---:|---:|---:|---:|
| 10⁻² | 1.8707–1.8742% | 15.22% | 154 |
| 10⁻⁴ | .03021–.03027% | .245% | 15548 |
| 10⁻⁶ | .0004171–.0004180% | .00337% | 1554948 |

The first fails even at constant input. At a layer-one launch, any nonzero reading through the incoming shell requires a layer-two event there. Its probability is at most πhλ₁/8 by the shell volume bound. [Shell.bilinear and lower](Shell.lean) give the resulting 1/probability−1 relative variance floor for a nonzero-mean real reading zero outside the hit. Monitoring a strict null gate vetoes the incoming shell completely. For fixed such launch the unit two-leg score also has O(1/h) second moment as h decreases. Bound its square by a constant times the square of the incoming count divided by h², using the bounded layer-two null degree. The incoming factorial count is controlled by the Palm count bound K times its O(h) mean. Thus the exponent is sharp in that setting.

## Finite-strength feedback

**Analytical extension.** In a uniform magnetic field put W=U L. Then D_g W=I+E_g with E_g(x,y)=[t+g V(x)+b² z(x,y)/4] W(x,y). This is a different expansion from the smooth seed. For each insertion send the negative residual using L_h on a fresh timelike layer and apply the local V at arrival. At termination use one exact W from the current event. Its depth-j mean is W*(−E_{g,h})^{*j}. All intermediate local multipliers can therefore be changed without fitting a new endpoint rule. For fixed h>0 and compact depth T the second-moment bound of [launch.md](launch.md) still applies with a regular bound proportional to 1/h and a polynomial factor O_T((j+1)³) in the squared contribution from a terminal null launch, since its layer index is at most j+1 for j≥1. The j=0 term has the ordinary Palm bound. A polynomial does not affect convergence.

Each time density is ≤u du after angular integration, even in the shell. If |t+gV+b²z/4|≤M on the window, the absolute mean at depth j is at most Mʲ T^(2j+2)/(2j+2)!. For continuous bounded insertions and compact continuous tests, dominated convergence in the time, angle and shell variables gives the limit as h decreases to zero. Summability permits passing that limit through the mean series, recovering the retarded inverse by telescoping. This supplies a local dynamical approximation, with no uniform variance statement at zero resolution. It uses externally given metric intervals and external control of V. A final lookup of the exact kernel would not supply the same internal sequence.
