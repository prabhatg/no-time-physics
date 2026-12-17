# What a compact field stores on a wall

[Protocol](plan.md) · [Analytical checks](bound.py) · [Bounds](bound.log) · [Contact simulation](collide.py) · [Resolution](grid.log) · [Trace test](trace.log) · [Winding test](winding.log) · [Lean](Wall.lean)

**A wall and its compact endpoints do not specify its energy.** With the same vacua and the same pressure, the short interpolation has tiny additional tension. A different lift around the circle has enough surface energy to change the dark matter budget. Producing and retaining that winding would be a separate physical requirement.

## Isolated planar core

Use a canonical angular field fθ, f²=M mp, M=2.435×10¹⁸ GeV, mp=.938272 GeV. The test potential is

    U = χ[2−cos(θ+D)−cos θ],     D=δ(1−y⁷),     δ=.005,     y=φ/v,
    U = 2χ[1−cos(D/2) cos(θ+D/2)],     m=√(2χ)/f.

Use [the susceptibility scale](https://arxiv.org/abs/1511.02867) χ^(1/4)=75.5 MeV and repeat at 75 and 76. A cosine over the entire circle and an identical copy are model assumptions. Large excursions are particularly sensitive to the shape away from the minimum. Use v the positive tree root and the [prior heavy tension](../../LAW-0257/bias/README.md) σ=6.0100448094×10¹² GeV³. In the late even limit y tends to −1 left and +1 right. Take the thin-core step D=2δ left and zero right. The compact minima are −δ and 0, with bulk difference P=2χ(1−cos δ)=8.12320×10⁻¹⁰ GeV⁴. The force pushes the wall left. A static calculation must pin it. The conserved normal stresses on the two sides differ by P. A single wall with this bias cannot remain static in isolation.

Let the core angle be −a, ℓ=√cos δ. On either half-line subtract that side's vacuum energy. Completing the kinetic and cosine potential square gives f²(θ′∓2mᵢ sin((θ−θᵢ)/2))²/2 plus a total derivative, with masses mᵢ=ℓm,m. For each prescribed core angle on the short path the saturating solution has tan((θ−θᵢ)/4) equal to its core value times exp(−mᵢ|x|). Integrating gives

    E(a) = 4 f²m [ℓ(1−cos((δ−a)/2)) + 1−cos(a/2)].

Stationarity makes θ′ continuous. Thus tan(a/2)=ℓ sin(δ/2)/(1+ℓ cos(δ/2)). The minimum at a=.00249999219 adds 76.15552 GeV³, about 1.267×10⁻¹¹ times σ. The quadratic answer E₀=f²mδ²/4 is high by 3.26 parts per million. The thickness scale ratio m/mI is about 5×10⁻¹³.

Two checks in the even approximation isolate the error of the prescribed core. The supplied even kink obeys dy/dx=mI(1−y⁴)/4. Since 4(1−y⁷)≤7(1−y⁴) on [0,1], the integral of the absolute offset change from the step is ≤14δ/mI. Hence every fixed θ profile changes energy by ≤14χδ/mI and so does the infimum. This is below 2.81×10⁻⁹ of the step excess at all three input points. Also a minimizing negative bulk y must have |1−y⁴|≤√P/G²=t because y=−1 is a trial point and all terms are nonnegative. Thus ||y|−1|≤t, giving relative gap change ≤7δχ(1+t)⁶t/P < 2×10⁻⁸. These are separate bounds. They do not enclose the self-consistent heavy profile, hot susceptibility, or all counterterms.

## The core's own trace and a second path

The [trace extension](extension.md) uses the surface action with local rest energy σ A³, ln A=β f sin θ/M and β=1/√6. This adds σ[exp(−B sin a)−1] to E with B=3β f/M and j=Bσ/(2f²m)=.000187493. Work at leading weak gravity with the bulk potential as displayed above. Corrections from multiplying the QCD bulk energy by A⁴, metric backreaction and plasma forces are outside this calculation. The short-path derivative divided by 2f²m is

    sin(a/2)−ℓ sin((δ−a)/2)−j exp(−B sin a) cos a.

It increases on [0,δ]. [Bisection](trace.py) gives a=.00268748542 and 64.30427 GeV³ excess. Omitting the core trace therefore fails a 1% relative gate on the extra tension, despite the tiny change in total tension.

[Exploratory winding challenge](winding.md). Keep the same compact vacuum values at infinity, but go from −δ to −2π through −a with δ<a<2π. The two halves again saturate their separate square bounds. Now

    E₁(a) = 4 f²m [ℓ(1−cos((a−δ)/2)) + 1+cos(a/2)] + σ[exp(−B sin a)−1].
    E₁′/(2f²m) = ℓ sin((a−δ)/2) − sin(a/2) − j exp(−B sin a) cos a.

[Arb](winding.py) bounds the derivative's slope above zero on [2.6,3.4] and brackets the stationary point at a=3.0004527835. Thus there is a strict local minimum for this pinned branch. Its excess is 9.73569×10⁷ GeV³, about 1.620×10⁻⁵ of σ. The minimum is local in the compact profile with the prescribed heavy interface. The earlier width comparison uses a fixed profile and does not model surface-source smearing.

Apply [the earlier radiation benchmark](../../LAW-0257/bias/README.md), area density 2×.8 H with annihilation P=1.6(σ+E₁)H, g=10.75. At T=13.764 MeV one winding on every such sheet carries E₁/(σ+E₁) times the wall budget. That is **2.44629 times .4374643 eV per entropy**. To leading order in E₁/σ a product of coverage fraction and retained cold fraction ≈.409 could match this energy scale. This is an inverse requirement. Winding is an independent initial or dynamical datum. Starting in a common continuous lift without defects gives no justification for this population. A periodic slab may pair opposite oriented paths so the total degree vanishes. Localized winding can disappear in collisions or through defects if the radius is dynamical. A noncosine potential may change even the metastability test. Neither cold yield nor production probability follows.

## Two unwound walls approaching each other

Test the short path dynamically. The heavy cores are prescribed to move inward at equal speeds v, false phase |ξ|<−vτ for τ<0 and absent thereafter. Put τ=mt, ξ=mx, γ=1/√(1−v²), q=θ/δ and I the indicator of this interval. Start at τ=−10/v with both field and velocity of the following linear solution. The scaled compact equation without the direct trace is

    qττ−qξξ + c sin(δ(q+I))/δ = 0,    c=1+(cos δ−1) I.
    q₀ = −S(γ(ξ−vτ)) + S(γ(ξ+vτ)),
    S(x) = exp(x)/2 for x≤0, 1−exp(−x)/2 for x≥0.

This solves the linear equation with potential term q+I by the boost identity. A single translating profile emits no waves at constant speed. At contact q₀=0 and ∂τ q₀=γv exp(−γ|ξ|). Restoring units, the contact energy per area is E_v=f²mδ²γv²/2. The fraction relative to two heavy sheets is E₀v²/σ. The explicit motion changes source energy. External agents maintain the speeds and remove the cores, so this is a driven test, without conservation of the compact subsystem. The initial state includes the moving profiles. No outgoing data are set at the collision.

The linear direct trace adds −(j/δ) times the sum of the two exponentials exp(−γ|ξ∓vτ|), with the expected 1/γ suppression of a moving δ-function source. It assumes the core trace vanishes at contact as for conversion into null debris. At contact the two velocity contributions cancel, while the field and its gradient give E_j=2 f²m j²(γ+1/γ). This is also the D=0 control at fixed j. If both offsets and j vanish there is no response. Setting v=.5 gives a +3.94% energy correction. This term is linearized in the surface coupling. The static result above retains the full periodic dependence.

For a linear free field each mode contributes m/ω of its energy to a late rest budget if particle number is conserved. The Fourier transform of exp(−γ|ξ|) is 2γ/(γ²+k²). The two terms are in separate field and velocity quadratures. With r=γv and b=asinh(r)/r, substituting k/γ=tan u then integrating in sin u gives

    R_v=(4/π)[(1+1/(2r²)) b − γ/(2r²)],    R_j=2(γ+b)/(π(1+γ²)).

| v | E_v (GeV³) | E_j (GeV³) | Combined linear rest fraction | Upper cold equivalents using total contact energy |
|---:|---:|---:|---:|---:|
|.50|43.97|1.73|.814|5.0×10⁻⁷|
|.90|283.04|2.34|.669|1.57×10⁻⁶|
|.99|1058.22|6.19|.392|1.90×10⁻⁶|

Last column rounds up at central inputs. Multiply the linear fraction (E_v+E_j)/(2γσ) by the upper nonlinear factor below and by 151014 targets, the whole wall energy per entropy at the same radiation benchmark, taking all the wall energy to pass once through such collisions. Using the same scaling coefficient at all speeds is a budget stress, without a predicted network velocity distribution. Direct production of new traceful species, false vacuum work, acceleration and repeated encounters would change the budget.

An explicit contrary preparation replaces every false region homogeneously in much less than m⁻¹, retaining its old angle. The new potential at θ=−δ equals P. A half-volume replacement at the nominal deadline would have ≈75507 energy equivalents if all become cold. Removing the D term suddenly injects compact excitation at the expense of disappearing vacuum energy. A propagating causal wall does not implement that switch. These extremely different answers preclude using the static gap alone to calculate abundance.

## Continuum error and simulation

Let e be the exact driven solution minus the linear one with the same preparation. Keep the direct source linear if present. Let Z²=∫(eτ²+eξ²+e²)dξ. With F=1+2j/δ, or F=1 without trace, the linear q+I has sup norm ≤F and L² norm ≤F/√γ by summing the two exponential tails. For |e|≤1, the residual function s−c sin(δs)/δ has derivative bounded by K=δ²[1+(1+F)²]/2. Its value on the linear solution has L² norm ≤D=δ²(1/2+F²/6)F/√γ. The wave energy inequality gives Z′≤KZ+D, with Z initially zero. Thus Z≤DL exp(KL) over L=10/v. This closes the bootstrap by the one-dimensional |e|∞≤Z inequality. The argument uses finite-energy solutions, or smooth approximation and an energy limit with prescribed bounded bulk step. The shared singular trace cancels before estimating e.

At contact the true cosine potential is bounded above by the quadratic one. Hence the relative upward correction is ≤2t+t² for t=Z/(√γ v), under .00130 for the cases above. For j=0 the lower bound follows from kinetic energy alone with factor (1−t)². [Arb](bound.py) encloses constants, not a discretized PDE. [Numerical check](collide.py) uses a periodic box [−52,52), cell-centered leapfrog with time step half the spacing, cell-averaged step force, no trace source. The δ=0 row denotes the linear scaled control. [Grid results](grid.log) give relative nonlinear contact errors .03186, .00798, .00198, .000485 and .000110 at 10 through 160 cells per inverse mass. The coarsest mesh fails 1%. At 160 the linear and nonlinear rest diagnostics are .823066 and .823067 vs .823168 from the continuum linear calculation.

Run bash replay.sh with built Mathlib or add --skip-lean. Thirteen [Lean results](Wall.lean) check algebraic implications, nine Z3 exclusions and three witnesses check restricted polynomials. Arb at 128/192 bits checks the displayed point inputs. Branch selection, continuum equations and energy estimates are analytical. No empirical likelihood. Duration and length both use a supplied metric, including the speed, area and Hubble calibration. A fundamental metric with identical records remains possible.
