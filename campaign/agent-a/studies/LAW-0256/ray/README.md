# Measured acceleration fixes the instantaneous slope only

[Initial protocol](plan.md) · [Cases](test.log) · [Alternative](extension.md) · [Transfer](transfer.log) · [Lean](Ray.lean) · [Checks](check.log)

For the [B #549](https://github.com/prabhatg/no-time-physics/pull/549) challenge take the undamped, flat, short-patch scalar y_tt=Δy+f(y), f(y)=y³(1−y⁴)/4. Use +−−−, p=y_t, S=sgn(p)√(p²−|∇y|²) where timelike, u=∂y/S, D=u·∂, θ=div u. The sign choice keeps u future directed.

## Differential identity

Differentiate S² and commute derivatives to get ∂ⱼS=uⁱ∂ᵢ∂ⱼy. Expand the right side as D(Suⱼ). Thus aⱼ=Duⱼ=(∂ⱼ−uⱼD) ln |S|. At an event in an orthonormal rest frame, ∂ᵢu⁰=0 by normalization and the spatial derivative block is symmetric by the gradient representation. In div a = Dθ+(∂ᵢuʲ)(∂ⱼuⁱ), the trace of the square therefore involves only the spatial block. Subtracting its trace part gives Dθ=−θ²/3−σᵢⱼσⁱʲ+div a, using squared norm without a factor 1/2.

At a fixed reflection center, gradients of y,p vanish, so θ=−Δy/p, a=0 and ∂ₜa⁰=0. Write kᵢ=−yᵢᵢ/p along principal axes. The spatial second derivatives of S there are pᵢᵢ−yᵢᵢ²/p. Taking the divergence with the projection term retained gives

    A=div a=−Δp/p+Σ kᵢ²+Δy p′/p²,     p′=Δy+f(y).

[Lean](Ray.log) checks the component implications from differentiated normalization, commuting product and quotient premises, rest-frame symmetric block and reflection assumptions. Calculus, timelike domain and choice of local frame are analytical inputs. The central slope Dθ=−Σkᵢ²+A has also been checked by advancing the [PDE](plane.cpp) forward and backward one time step.

## What survives

Launch at b with v=√((.99945−(1−b⁴)²)/16), using Zᵢ=(cos(ωᵢ xᵢ)−1)/ωᵢ², ω=(2,2)2π/64 or (6,2)2π/64 for competing maxima. Set y=b+vΣ kᵢ Zᵢ and p=v+(f(b)/v−Σ kᵢ)(y−b)+v(A−Σ kᵢ²)Σ Zᵢ/2. The [test](test.py) adds velocity bumps proportional to exp(1−1/(1−r²)) on |r|<1, r=(radius−5)/1.25, for two A=0 cases. The opposite bumps here do not match total energy. The separate [spherical test](../shell/README.md) does.

For each launch infer A and k from centered fourth-order differences. Evolve the symmetric quarter of the periodic plane on N+1 sites per axis with h=32/N and RK4 step h/12. The third direction is invariant. Use cubic Hermite interpolation to locate descending |y|=1 after the outer turn. Signed mechanical loss is .99945−16p² there. At N=128 all 13 launch slope residuals are below 5.7×10⁻⁸. Absolute mean energy drift by 16 is below 2×10⁻⁹. Relative losses change by up to .513% against N=64.

Compare θ_free(s)=Σ kᵢ/(1+s kᵢ) and θ_free+sA, using launch data only. The acceleration correction halves the absolute θ error at s=.5 in **5/10** nonzero A cases. Both competing maxima fail. Substituting these rates into y″=f−θy′ through the descending crossing misses the 1% loss gate for **all 13** on both prescriptions. At equal initial A≈0 the two shells give .03280 and .03554. Identical central germs require equal launch predictions. The rate continuation through p=0 is a heuristic. No central derivative correction restores missing spatial information, repairs the earlier edge selection or ranks competing maxima on the full torus. Those two earlier misses remain.

## An exploratory correction that uses the incoming field

After scoring, use the entire spatially resolved launch. Subtract the homogeneous solution B at the central initial state, transform both perturbations by cosines, and solve δₖ″=(f′(B)+Lₖ)δₖ with the stencil Laplacian eigenvalues Lₖ. Evolve a nonlinear center Y″=f(Y)+Σ Lₖδₖ. [Transfer](transfer.py) omits initial coefficients below 10⁻¹² in combined absolute amplitude. It reconstructs rather than measures the later Laplacian. All 13 fine losses are within 1.82%, eleven within 1%. Both saddles miss 1%. The reversed case uses the sign symmetry and counts as a control. This method assumes supplied geometry, synchronization and Cauchy data across the plane. Its linear evolution ignores feedback of mode scattering. No extrapolation to random cosmological profiles.

Run bash replay.sh or bash replay.sh --skip-lean. Nine Lean results, two UNSAT and one SAT check, and Arb 128/192-bit comparisons on printed inputs widened by 10⁻¹⁰. The PDE, derivative estimates and solver results remain numerical. A field-level crossing is a record. Its coordinate duration, normalization and curvature use a background metric throughout. A metric twin remains possible.
