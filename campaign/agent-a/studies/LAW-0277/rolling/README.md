# A delayed homogeneous transition and its early cost

**Independent physical challenge, numerical.** A negative curvature below the nominal transition density can coexist with a nearly unchanged expansion history through today. Holding the same early displacement and charge fixed, increasing the scalar instability rate from 2 to 60 times the reference Hubble scale reverses the predicted sign of redshift drift at z=1. However **all five preparations fail** an earlier expansion check when continued backward. These are finite-time counterexamples to immediate departure from U, without evidence for a viable cosmology.

[Forward design](design.md) · [Dynamics](finite.cpp) · [Raw results](finite.log) · [Exploratory extension](earlier.md) · [Backward code](earlier.py) · [Results](earlier.log) · [Checks](check.py)

## Evolution

Use the shared scalar action at h=0. Fix H⋆=1 and 3M²H⋆²=1 with reduced Planck mass M, c=ℏ=1, flat expanding FLRW and minimally coupled visible matter. D=.25, B=.70, baryons .05, radiation .30/3400 in present reference units. H⋆ is a common dimensional reference. Even U has H(1) slightly above 1 from radiation. All scalar frequencies are angular. Let x=s/v, μ=√λ v, r=n₀/nc=1/8, m=10⁶ and α=g²v²/m²=4Br/D. Define a real two-vector Y by

    R(cos θ,sin θ)=√D Y/(m a^(3/2)),   W=Ydot/m,   p=xdot/μ.

No circular constraint is enforced during evolution. The full homogeneous equations in proper time are

    pdot=−3Hp+μx(1−x²−r|Y|²/a³),
    Wdot=−m[1+αx²+(9/4)P/m²]Y,    adot=aH,
    ρ_s=2Bp²+B(1−x²)²,   P_s=2Bp²−B(1−x²)²,
    ρ_χ,P_χ=D/(2a³)[|W−3HY/(2m)|² ± (1+αx²)|Y|²].

P is total pressure, including radiation. Here χ includes the portal term. The rescaled oscillator uses −3Ḣ/2−9H²/4=9P/4 from H²=ρ and Ḣ=−3(ρ+P)/2. At each evaluation the positive expanding quadratic root enforces H²=ρ with instantaneous radial and angular kinetic energy. Y₁W₂−Y₂W₁=1 expresses comoving charge conservation. A midpoint update rotates each oscillator exactly at frozen midpoint frequency. At recombination set Y=(1,0), W=(0,1), p=0 and vary x. The launch includes the kinetic energy of dilution. The model supplies the metric, the clock and the mass, while conserved charge alone fixes neither duration nor length.

## Predictions from recombination onward

All starts satisfy |P_χ|/ρ_χ<.00058 and ρ_χ/(D/a³)<1.00065 at launch. U uses dust plus B and the same baryons and radiation. The signed drift at z=1 is [2H(1)−H(.5)]/H⋆. It requires a comoving source and a proper clock. The last column is a future expansion ratio, inaccessible today.

| μ | Seed x | x today | H/H_U today | Drift/H⋆ | H/H_U at a=1.5 |
|---:|---:|---:|---:|---:|---:|
| U | — | — | 1 | +.23901 | 1 |
| 2 | 0 | 0 | 1.00000 | +.23901 | 1.00000 |
| 2 | .0001 | +.00000133 | 1.00000 | +.23901 | 1.00000 |
| 20 | .0001 | −.000083 | 1.00000 | +.23901 | .99584 |
| 60 | .0001 | −1.19166 | .82518 | −.11065 | .51290 |
| 20 | .01 | −.00826 | .99999 | +.23899 | .77143 |

Only μ=60 crosses the .01 drift-difference threshold. At μ=20 the two initial displacements look alike at the adopted resolution today while their future expansion differs considerably. No attempt is made to infer a probability for the seeds. Spatial fragmentation, metric perturbations, seed generation and quantum fluctuations remain untested.

## Early veto

**Exploratory after the forward score.** Keep the same radiation law to a=10⁻⁹. Integrate in ln a using unscaled physical amplitudes U=Y/a^(3/2) and momenta a³Udot/m, a³p. Earlier than mass oscillations, the comoving momentum of a freely moving scalar can approach a nonzero constant and its kinetic energy then scales as a⁻⁶. The five starts already yield (ρ_χ+ρ_s)/ρ_r≈39 at a=10⁻⁵ and **3.930–3.933 × 10⁹** at 10⁻⁹. All fail the .1 expansion screen. This simplified test does not predict light element abundances. A larger m or different preparation needs a separate test.

## Replay and resolution

Run bash replay.sh with g++ (tested 14.2.0), Python and the pinned parent dependencies. The forward file columns are μ, seed, refinement, a, x, H/H_U, drift/H⋆ (zero placeholder before a=1), P_χ/ρ_χ, ρ_χ a³/D, P/ρ, peak |x| after the first step, peak absolute comoving charge error and integrated log H minus the constraint value. Halving steps changes x by at most .000570, H/H_U by .000030 and drift/H⋆ by .000025 over the reported endpoints. The maximum charge error is below 2×10⁻¹⁰, and the log H residual is below .000006. The instantaneous oscillation phase in pressure is sensitive to refinement. Total P/ρ moves by up to .00244. The backward DOP853 calculation changes the density ratios by less than one part per million between tolerances, with charge errors below 4×10⁻⁹. These are numerical diagnostics, without certified truncation bounds.
