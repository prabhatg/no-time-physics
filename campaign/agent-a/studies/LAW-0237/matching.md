# From a central clock to a material boundary

[Positive center](center.md) · [Einstein response and tilted maps](exterior/README.md) · [Compact test](exterior/profile.md) · [Interval log](exterior/profile.log) · [Scale estimates](scales.log)

## A finite region cannot absorb an arbitrary rate difference

In a weak leaf proper frame let Z(τ,r) be the smooth hub time coordinate normalized to the weak hub rest frame. Compare fixed endpoints at r=0,R and write Δ(τ)=Z(τ,R)−Z(τ,0). If |∂ᵣZ|≤s along each slice and the mean differential rate at the ends is at least g>0 over a duration L, integration in space and time yields

    g L ≤ Δ(final)−Δ(initial) ≤ 2Rs.

For g≥.4 and s≤1 this gives L≤5R in light units. [Lean](Moving.lean) proves the inequalities given the endpoint bounds and integrated relation. The calculus and frame assumptions are analytical. At the [dense center](center.md) a_L<.63 while the expanding background has a₀>1.0304. At rest to leading order these are ∂τZ at the respective ends. The rate gap must persist after redshift, endpoint motion and frame corrections. The numerical margin over .4 from this coarse estimate is small. With a matching radius equal to a solar radius the bound is 11.60 seconds for the stated assumptions. R is the radius **of recovery**, which could greatly exceed the material radius. The argument also permits alternating rates, wide transitions, a large spatial time gradient or different endpoint data. A bound on that gradient is a hypothesis, independent of central positivity. A redefinition of hub coordinates changes the endpoint comparison and the gradient together. This is no invariant lifetime bound on all metrics.

A second limitation comes from the [vacuum monopole](exterior/README.md). With weak regular scalar maps, bounded exchange and subleading hub tides, the four leading scalar energy coefficients sum to zero in the material frame. For B≠0 avoiding an adverse sign requires a conformal map and vanishing tilt to leading order there. This leaves a possible transition near the surface or a comparable time-dependent tide. The static calculation below probes precisely one such surface.

## A compact challenge with the same interaction

Use A=1, B=−1. Prescribe constant weak temporal eigenvalues (.50490099,1.03966985), rounded from the cold large-N limits, retaining the leading effects of the nontrivial maps. These local weak equations have no expanding radiation bath. They do **not** join the expanding solution above. Compare [an independent choice of interaction and lapse](exterior/README.md). Use the weak limit at fixed load before examining short waves. A pressure supporting a weak star enters at relative order compactness. Matter is a specified static source here. Resolving its dynamical sound and the zero-density surface requires a further model.

Let x=R_L/R_star, h=(x−.99)/.01. Take local mass density proportional to one below .99, 1−3h²+2h³ in the transition, and zero outside. This is continuously differentiable and nonincreasing. Its mean load T=2G∞M_body(<R_L)/(p m²R_L³) falls from T_c=1015.135879 to 1000. The exact derivative is dT/d ln R_L=3(T_c f−T) for local fraction f. Insert it in the derivative of the two algebraic radial equations in the [shell calculation](exterior/shell.py), giving the radial eigenvalues and metric Hessians. At the surface the slow and spatial responses relative to the short-distance Einstein calibration are 1.00049515 and .99999060. The extra force is nearly hidden.

[Arb](exterior/profile.log) encloses the roots in a common interval Newton box for every 999≤T≤1017. Its interval Jacobian is invertible. This connects the narrower enclosures and the vacuum boundary. One hundred boxes check positive map eigenvalues and J,W. Two hundred boxes check the radial quadratic sign throughout the taper, the temporal sign through h=.70, and the angular sign through .55. Static coefficients are healthy when negative definite in the Wick convention. The center has the uniform-density derivatives. Here are the determinant brackets by continuity, without a uniqueness claim.

| Test | Transition coordinate h | Physical meaning in the reduced model |
|---|---:|---|
| Angular determinant changes sign | .61462882 to .61462887 | A tangential stiffness passes through zero |
| Time determinant changes sign | .99653810 to .99653811 | The kinetic normalization becomes singular |
| Angular imaginary pole at h=.70 | .69985812129 < Im ω/q_hub < .69985812131 | Growing mode before kinetic failure |
| Radial imaginary pole at h=1 | 130.34883295 < Im ω/q_hub < 130.34883297 | A different failure where temporal inertia is already indefinite |

At h=.70 the time, radial and angular determinants are about 130.32, 371.35 and −63.96. At imaginary frequency the tensor denominators stay positive. A zero follows from opposite determinant signs bracketing the pole after eliminating both Einstein responses, without dividing by a null graviton denominator. The wave must resolve the 1% layer and fit below local cutoffs, including its frequency. The result is for a local principal equation. A globally normalizable mode of the finite star has not been constructed. A second finite-shell test at A=.25, B=−4 gives a radial ratio 26.43270502. That shell is independent of the taper.

## Canonical scales and what would invalidate a pole

Use physical displacement χ=δπ with map x+∂π/Λ₃³, Λ₃³=m²M√p. The local time quadratic form is χ̇ᵀKχ̇/4 where K is −4 times the Wick coefficient. Canonical time coordinates use K^(1/2)χ/√2 for positive K. A dimension-seven scalar vertex g₃(∂χ)²□χ/Λ₃³ on a single direction of inertia Z=K_mode/2 has nominal scale Λ₃√Z/|g₃|^(1/3). This is a vertex estimate. Spatial sound speeds, constraints, other vertices, background gradients and possible cancellations matter.

One concrete mixed vertex can be read directly before nonlinear field redefinitions. Set D=aζb², ζ the radial eigenvalue. In leaf coordinates choose a unit tensor polarization diag(1,−1,0)/√2 on the three spatial axes. The time and second-spatial Hessian minor couples through the first tensor component with complementary derivative A+B(b−1). Pull its measure and derivatives to the hub, giving a²b²/D. The leaf tensor time normalization gives √D/a for the canonical tensor in the coupling. Maximizing the squared L displacement at unit canonical norm gives 2(K⁻¹)_LL. Thus the magnitude multiplying this minor per Λ₃⁻³ is

    |A+B(b−1)| a b² · 2(K⁻¹)_LL / √(2D).

The [numerical check](scales.py) gives .4673 in flat space and .001464 at h=.70, or scales 1.289 and 8.808 times Λ₃ for this operator alone. The minor includes its mixed derivative square. A collinear single wave can make it vanish. This coefficient depends on field basis and is not a unitarity bound. As det K tends to zero from the positive side with nonzero K_RR, this canonical factor diverges for nonzero vertex. A strictly positive uniform perturbative scale through the kinetic crossing cannot be inferred. Small angular speeds already compromise purely temporal normalization.

* For the inherited [quartic exterior at T=10](../LAW-0236/star.md), the time factors √Z are about 1.21 and 7.65. The nominal Λ₃/q_hub is 8.40×10⁸ at q_hub bR=1000. Both q and .4830q fit the indicated power counting. That shell does not occur for the heavy mass and example densities.
* At the [quartic radiation peak](../LAW-0236/cosmos/README.md), formal growth is .25020q at q=10m and .24742q at 10⁵m. For 15 meV, q=10⁵m is 4.05×10⁻⁵Λ₃. For the three light calibrations it is at most 3.52×10⁻¹¹Λ₃. A homogeneous pole below a nominal scale does not demonstrate control of a plasma with particles above it.
* A physical lower bound on the smallest cutoff of **all** canonically normalized vertices in either background is open. A finite-wavelength instability inside that bound has not been certified. Declaring both poles outside the theory solely because kinetic eigenvalues vanish elsewhere would also exceed the calculation.

## Which cone matters?

A visible observer could compare two packets emitted at one event and detected by the same massive clock over an independently surveyed path. After calibrating production and detector delays, a negative delay relative to a light packet detects faster transport in that band if the extra mode couples and survives. Distinguish group delay from the first causal response. The high-frequency front needs ultraviolet dynamics. A round trip removes distant synchronization and retains reflection delays. Photons alone cannot measure a hidden cone.

Use well-posed evolution, positive physical inertia and a global time function increasing along every accessible signal and conversion as the minimum causal requirement in this model. A wider cone can pass this criterion. A demand that every signal remain inside the visible light cone is a separate falsifiable postulate. The central expanding event violates that stronger demand. Neither a local common time direction nor an arrival advance proves a global result. The old order-T cone estimate assumes a near-zone weak profile. For a heavy field and macroscopic R≫1/m there is no such vacuum near zone surrounding the whole object. One must solve the finite-range response first.
