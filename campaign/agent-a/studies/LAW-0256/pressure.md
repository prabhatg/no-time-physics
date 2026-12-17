# A pressure reading and a counterexample to forecasting it

[Lean](Volume.lean) · [Arb and Z3](check.py) · [Finite windows](tent.log) · [Rivals](twist.log) · [Forward test](closure.log)

## Common dynamics

In a small flat Jordan patch use z=mI t and X=mI x with unit signal speed. Adopt the [preceding action and calibration](../LAW-0255/front.md) in its late approximation. The local Lagrangian in G⁴ units is 16∂y·∂y−U with signature +−−−, y=φ/v₀, U=(1−y⁴)², mI²v₀²=32G⁴. Add effective drag g=3H/mI+γy⁶, H=G²/(√3 M), γ=mI²/(64πv₀²). The suppressed decay channel is a phenomenological energy sink. Set p=∂z y and f=−U′/32. With K=16p², D=16|∇y|²,

    ∂z p = Δy + f − gp,       ρ=K+D+U,        P=K−D/3−U,
    Θ=ρ−3P=4U+2D−2K = 4(1−y⁸)−16□y²−32gyp.

The last identity follows by the product rule. The same Θ drives the [metric response](source/README.md). This P is one third the sum of the three principal pressures, including the inactive direction in plane runs. A single realization need not be isotropic. H is held fixed and coordinates do not expand in these simulations. The large branch has G=1500 GeV, mI=10.7819495619 GeV and v₀=1180484.28888 GeV. The small branch uses G=11 GeV, mI=.0950096246829 GeV, v₀=7204.3160519 GeV. Both use M=2.435×10¹⁸ GeV. The scale factor change is below 6×10⁻¹¹ over the large-branch run. Phases may still be sensitive to the approximation.

## A sharp finite-window bound

Use a periodic census. Denote spatial means by bars. Let Q=mean y², N=mean y⁸, E=mean ρ. Use a bracket for the normalized triangular average on [0,T] with density 4 min(s,T−s)/T². Two integrations by parts give

    q ≡ [mean Θ]/4
      = 1−[N]−(16/T²)(Q(0)−2Q(T/2)+Q(T))−8[mean gyp].
    w = [mean P]/[E] = (1−4q/[E])/3.

Thus w>−1/3 exactly when 2q<[E]. For prescribed [E] the sign can be read using amplitudes on the completed window. Even gyp has primitive (3H/mI)y²/2+γy⁸/8. The numerical check integrates the actual drag term. For E≤1.01, Cauchy gives 0≤Q≤√(1+√1.01)=C since E≥mean U≥(1−mean y⁴)². Hence the absolute endpoint correction is at most 32C/T², **.004532 rounded up at T=100**. With |y|≤2 and these parameters, 8|mean gyp|≤8(3H/mI+64γ)√(C E/16)<10⁻⁹. The short-patch result concerns the scalar alone. Additional stresses and spatial boundary flux are separate inputs.

This weight is **minimax for the endpoint uncertainty given only the range of Q**. For any normalized window supported on [0,T] whose second distributional derivative μ is a finite signed measure, extend the weight by zero. Integration twice gives ∫dμ=0 and ∫(s−T/2)²dμ=2. Therefore μ⁺ and μ⁻ have equal mass at least 8/T². The supremum of |∫Q dμ| over 0≤Q≤C is C times that mass by the positive/negative decomposition. The tent attains equality with masses 4,−8,4 divided by T² at 0,T/2,T. This is an optimal bound over a relaxed set of unknown records. It need not be sharp for actual solutions. Lean checks the finite endpoint, moment and mass implications. Distribution theory and integration by parts are analytical assumptions.

This is a causal reading at the **end** of a record. It supplies no advance knowledge of [N]. A triangular average cannot repair a wrong time calibration or an unknown energy scale. Nor does it determine angular, gauge or particle distributions.

## Can a one-point state predict the future?

Agent B [#549](https://github.com/prabhatg/no-time-physics/pull/549) proposed a closure. For any smooth test function h, differentiate the periodic average of h(y,p) along solutions. Conditional expectation projects the Laplacian against hₚ. Writing L=E[Δy | y,p], the resulting weak equation is

    ∂z P₁ + ∂y(p P₁) + ∂p((f−gp+L)P₁)=0.

P₁ is the one-point probability measure, allowing atoms. The Lean theorem weakPDF verifies this projection for any finite weighted survey given the conditional residual property. Chain rule, weak derivatives and the limit are analytical. If L is supplied at each time the law is exact. Initial knowledge of L is insufficient.

**A matched counterexample.** On a square torus with angles x,v of fundamental physical wave number κ, take

    y_j = a cos(x+sin(jv)/j),      p_j=0,       j=1,2,…

Extend constantly along the third axis. The phase b=x+sin(jv)/j is uniform and independent of jv modulo 2π. The gradient is −κa sin b (1,cos(jv),0). Thus even the full joint distribution of y,p and first spatial derivatives is identical, as are E, all one-point stress statistics and the initial conditional Laplacian. In fact

    Δy_j=κ²[−y_j(1+cos²(jv))+a j sin b sin(jv)],
    E[Δy_j | y_j,p_j]=−3κ² y_j/2,
    mean (Δy_j)²=κ⁴ a²(19/16+j²/4).

This missing power enters pressure immediately. Since p=0, E′=E″=0 initially even with drag. Differentiate Θ=2ρ+2U−4K twice and average. With B=Δy+f, mean Θ″=−64 mean(fB)−128 mean(B²). Terms involving f match. Hence

    mean Θ″_j − mean Θ″_i = −32 κ⁴ a²(j²−i²).

No deterministic autonomous forecast from these common one-point data can be exact on both preparations. The source of the failure is spatial organization. A new observable is mean (Δy)², accessible with a separate spatial calibration. Nothing here proves that adding one moment closes the entire hierarchy.

[Exploratory test](twist.py) at κ=.1, a=.85 predicts ΔΘ″=−.006936 for j=2 vs 1. At z=15 the numerical w pairs are (−.34365,−.26329), (−.34397,−.26353), (−.34397,−.26352) on 96²,192²,384². They straddle the acceleration boundary. The finest initial energies differ by 6.1×10⁻¹⁰ or less. The differing second derivatives are analytical. Crossing a particular threshold at 15 is a numerical observation selected after the run.

## Test of a constructive closure

Use the entire coarse z=200 empirical distribution, λ=mean(−yΔy)/Var(y), and L≈−λ(y−mean y). The gradient term 16λ Var(y) exchanges work with kinetic energy. The null sets λ=0, retaining the initial mean gradient energy as a constant term. Both have the same initial stress. This tests a static linear regression, not every time-dependent Gaussian mapping. One linear Fourier shell has exact L. For a band evolving by δy″=(6/z²+Δ)δy the early-stage bound can be made explicit.

On [200,210] let A=||δy₀||₂+10||δp₀||₂ for the centered fluctuations, with identical initial data. Take κ≤.04 and 0≤λ≤.0016 on this linear subspace. The Volterra kernel has integral 50. Its operator norm times this integral is ≤.0875 for either equation. Thus each solution has sup rms ≤A/(1−.0875). The operator mismatch has norm ≤.0016. Applying the same argument to the difference gives sup rms error ≤.08 A/(1−.0875)² <.09608 A. This certified coefficient is for the linear shoulder, excluding nonlinear harmonics. The nonlinear regression test does not assume this bound persists.

At the two [fresh seeds](closure.md), final w from the static closure is −.844 and −.902 vs +.089 and +.109. It fails decisively. In particular λ learned before fragmentation misses the later gradients and the large field occupation. A rescue must transport spatial information or memory. Neither the amplitude reconstruction nor the closure establishes a full cosmological exit.
