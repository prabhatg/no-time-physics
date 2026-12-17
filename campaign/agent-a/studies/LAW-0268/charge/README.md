# Can angular charge bind dark matter through fragmentation?

**At fixed global charge the lowest-energy configuration spreads over the entire box.** In infinite volume any fixed finite charge costs arbitrarily little energy. The broken O(2) model therefore has no conventional localized, absolutely stable Q-ball. A large angular fluctuation can coexist with almost no integrated charge, and the conclusion places no lifetime bound on a transient oscillon.

[B #575](https://github.com/prabhatg/no-time-physics/pull/575) · [Design](design.md) · [Checks](check.py) · [Log](check.log). Run `bash replay.sh`. The continuum reasoning is analytical. SymPy checks identities, Arb evaluates the coefficients and Z3 checks three reduced exclusions and a rival.

## Local charge is mobile

Consider the leading [two-field model](../plan.md) with canonical X,Y, φ=X+iY=r exp(iθ), z=r²/f² and potential G⁴(1−z²)². In an expanding periodic box the conserved quantity is

    Q=∫ a³ (X Ẏ−Y Ẋ) d³x.

The comoving density's derivative is a div(X grad Y−Y grad X). A region can gain or lose charge without violating total conservation. This formula remains regular at zeros. A purely radial solution has zero charge. An ensemble drawn from fluctuations need not have exactly zero charge in each finite realization. Opposite signs can cancel between regions. Circulation around a field zero counts winding and is distinct from this Noether charge. An angular particle number is yet another quantity. In the complete action an explicit angular potential adds −a³∂θV as a source. Gauge anomalies can also exchange charge. The exact symmetry below is a property of the leading equations.

## The fixed-charge minimum in any periodic physical volume Ω

Use a fixed time slice, physical gradients and q=Q/(Ω f G²). Write Z for the spatial average of z. For q≠0, Cauchy–Schwarz on the velocity and the internal rotation vector (−Y,X) gives kinetic energy density at least G⁴ q²/(2Z). At Z<1 this exceeds the whole energy of a homogeneous field with r=f and the same charge, where the radial velocity vanishes. At Z≥1 use the exact global supporting tangent for V(z)=(1−z²)²,

    V(z)−V(Z)−V′(Z)(z−Z)=(z−Z)²[(z+Z)²+2(Z²−1)] ≥ 0.

The mean total energy divided by G⁴ is at least V(Z)+q²/(2Z), with equality achieved by a spatially uniform rotation. The right side is minimized uniquely in Z≥1 at q²=8Z³(Z²−1). Equality requires zero spatial gradients and velocity proportional to the rotation vector with a common coefficient. For q=0 the constant vacuum suffices. This proof allows zeros in the competing field.

In Minkowski space the minimizer is a circular orbit with angular velocity ω=qG²/(Zf). Its energy density in G⁴ units is (Z²−1)(5Z²−1) and pressure is (Z²−1)(3Z²+1). Thus 3/5<w<1 at nonzero charge. At e=.5 the maximum possible |q| is 1.01394, r/f=1.02641 and w=.95169 for the minimizing state. In expansion these are instantaneous minimizers. They need not form a solution that follows the minimum at every time. At the [lighter first arrival](../../LAW-0266/fall/README.md), using |dθ/d(H₀t)|≈1.252×10⁻⁹ from the [angular audit](../../LAW-0267/angle/README.md), |q|≈4.49×10⁻¹⁹ for the homogeneous mode. The resulting minimum energy density is below 1.01×10⁻³⁷ G⁴. This is a bound on the energy **needed** to store charge. It is not a bound on energy carried by angular waves.

For fixed Q let Ω grow. Uniform rotation at f already gives total energy Q²/(2Ωf²). On infinite space choose r=f and a smooth initial angular velocity proportional to R⁻³ times a fixed profile of x/R, normalized by Q. The total energy falls as R⁻³ without a boundary defect. No nonzero finite charge attains zero energy. A conventional stationary ansatz φ=exp(iωt)ψ(x) with finite vacuum-relative energy also fails directly since the broken vacuum has nonzero radius at infinity and would carry infinite kinetic energy for ω≠0. In a finite periodic box a nonvanishing stationary profile with no phase winding has constant spatial phase by integrating div(r² grad θ)=0 against that phase. At its minimum and maximum the radial field equation requires z_min(z_min²−1)≥ω² f²/(8G⁴)≥z_max(z_max²−1). Monotonicity above one forces a constant. Winding states, time-dependent lumps and lifetimes require different tests. No stable charged relic follows here.

## Which long mode crosses the nonlinear epoch?

Let an entire prepared short-scale state, including velocities, be rotated by α. O(2) symmetry maps every subsequent field configuration and all currents to the rotated solution, with identical local stress, expansion and stopping surfaces defined by density. The exact zero-wave-number tangent to that orbit is δφ=iαφ. It solves the linearized equations even through nonlinear evolution. A negative transverse curvature by itself cannot amplify this **orientation offset**. Finite wave numbers and changes of angular velocity or energy are different perturbations.

Any complex orientation record Mₙ of spin n, such as the weighted average of exp(inθ) with rotation-invariant weights vanishing at zeros, transforms by exp(inα). The derivative of its phase divided by n is one where the moment is nonzero. A vanishing or unresolved moment gives no phase estimate. Charge, oscillation counts and energy fractions are invariant. In the separate-universe approximation this proves no linear curvature transfer from a pure rotation on the symmetric interval. The supplied expansion and wavelength calibrations remain essential, and an identical-record fundamental metric survives.

At the later QCD readout the preferred direction matters. Let F(θ) be an even differentiable late fraction of the reference dark matter for a uniform patch at rest. Consider two preparations with weights b and 1−b at angles ±θ₀. Give both the **same** long rotation α. Then

    F̄(α)=b F(θ₀+α)+(1−b)F(−θ₀+α),
    F̄(0)=F(θ₀),    F̄′(0)=(2b−1)F′(θ₀).

This counterexample keeps the same unperturbed yield for any such F, while the linear inherited entropy response can vanish or reverse. It describes independently read patches with negligible boundary contribution and equal entropy weights. It does not derive that distribution from the lattice. One may also take a uniform distribution of phases for which the mean of any periodic F is independent of the rotation, with generally different yield. A symmetric microscopic ensemble does not automatically imply either example.

For a numerical stress use the [earlier cosine model](../../LAW-0266/cmb/README.md) F≈.001508 and F′≈.002259 per radian near 1.56412. Borrow these values for the nearby lighter angle 1.564104 without recomputing the cosine evolution. Set the rms rotation equal to 2.15763715×10⁻⁶ and curvature power to 2.10255241×10⁻⁹ from [the lighter launch](../../LAW-0266/fall/stage.log). If the rest of dark matter is adiabatic, S=(2b−1)F′σθ and β_iso=S²/(S²+Pζ). Then b=1,.75,.5 gives 1.130×10⁻⁸, 2.825×10⁻⁹ and zero. These figures refer only to the inherited linear component. Nonlinear entropy, defects, an angular kick, explicit trace torque and a [separate relativistic remnant](../visible/README.md) can change both numbers. A phase histogram, angular momentum distribution and calibrated late entropy transfer are needed to reuse either .151% or 1.13×10⁻⁸.
