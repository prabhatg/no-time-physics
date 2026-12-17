# A mean peak can oscillate forty times without establishing a localized relic

Agent B #547 motivated this independent reduction. [Initial plan](plan.md) and [post-run extensions](extensions.md) distinguish the tests. In the [LAW-0254 outgoing approximation](../../LAW-0254/filter.md) use dimensionless proper background coordinates t, r in inverse inflaton masses, y = φ/v₀ and p = ∂ₜy. The time origin is the extrapolated shoulder pole. Durations and radii require a metric, calibration and a supplied field equation. A fundamental metric can reproduce these records. No bath, expansion, quantum noise after launch or entropy production enters this subsystem.

## Maxima of the filtered Gaussian field

Use the rms transfer per log κ

    D(κ,t) = A κ √8 t³ W(κt)/1280,   W(u)=15 j₂(u)/u²,
    A=1.4059782510375×10⁻⁵,   .005 ≤ κ ≤ .02.

Select maxima at t₀=180. Write D₀=D(κ,t₀), σⱼ²=∫κ²ʲD₀² d log κ, g=σ₁²/(σ₀σ₂), R*=√3 σ₁/σ₂. For height ν in σ₀ units and negative Laplacian x in σ₂ units use the isotropic 3D Kac–Rice density in the [BBKS convention](https://arxiv.org/abs/0806.0007)

    dn/(dν dx) = f(x) exp(−x²/2) Normal(ν | gx,1−g²) / [(2π)² R*³],  x>0.

Here f in peak.py includes the Hessian determinant weight and the negative-definite restriction. Integrate over ν first with the truncated Gaussian moments. For each bin substitute its weighted means ν,x in

    y(r,t)=√8/t + ∫ sinc(κr) D(κ,t) D₀
                   [(ν−gx)/σ₀ + κ²(x−gν)/σ₂] d log κ / (1−g²).

Here sinc(u)=sin(u)/u. Angular averaging removes the traceless Hessian term and the selected gradient vanishes. For p differentiate only the background and first D. Evolve each conditional mean once. Nonlinear evolution of a mean need not equal the mean of nonlinear evolutions. This omits shape scatter, tidal shear, competing peaks, the other sign, the rest of the spectrum and nonlinear corrections before launch.

|Selection|n / mI³ × 10⁹|Mean ν|Mean x|First y>1|Maxima above one by 760|
|---|---:|---:|---:|---:|---:|
|>1σ|9.039|2.100|2.395|absent|0|
|>2σ|4.713|2.594|2.688|598.1875|19|
|>3σ|0.855|3.371|3.212|463.1875|40|
|1–2σ|4.326|1.561|2.075|absent|0|
|2–3σ|3.858|2.422|2.572|662.625|11|

These estimates use 100 Gauss–Legendre nodes in κ, adaptive x quadrature and h=1/8. The return by 600 for >2σ is fragile. Launch the same selected ensemble at 120,150,180,210 using linear transfer and h=1/4. The >2σ times are 575.75,584.25,598.25,618.5 and >3σ gives 447.5,453.375,463.25,477.875. This systematic exceeds the grid shift by two orders of magnitude.

## Evolution and energy audit

Cell i has center (i+½)h, weight vᵢ=h²(i²+i+1/3). Solve

    p'ᵢ = [(i+1)²(yᵢ₊₁−yᵢ) − i²(yᵢ−yᵢ₋₁)]/vᵢ + yᵢ³(1−yᵢ⁴)/4.

Flux vanishes at zero and 840. The outer wall is beyond the continuum measurement cone for r≤200 and 580 elapsed units. RK4 step h/2, L=1/h. Volume averages use K=16p², U=(1−y⁴)² and half of each gradient energy 16j²(yⱼ−yⱼ₋₁)² per neighbor. With this gradient contribution G, energy E=K+G+U, isotropic pressure P=K−G/3−U. Summing the exact semidiscrete equations leaves inward work rate at R=jh equal to 16j²(yⱼ−yⱼ₋₁)(pⱼ+pⱼ₋₁)/Σv. Integrate at all RK stages. The maximum absolute E change minus signed work across all cuts and half-unit samples passes 10⁻⁴ at L=8 for nominal launches (worst 3.87×10⁻⁵ rounded up). Coarser runs fail, including 0.0607 at L=2. Small energy residual alone cannot verify phase accuracy.

* For >3σ the first ten maxima at L=8 have **negative** core excess E₈−E₈₋₂₄. E₈ falls from .94326 to .46272. First cycle Fourier-integrated work −.08979 includes −.01026 at |ω|≥1, versus −.08968 RK work at nearest half-unit samples. The spectral split uses the real DFT cross spectrum of the edge jump and velocity sum over a single cycle with left endpoint sampling. Even above the linear mass, near-field gradients and window leakage prevent assigning this to escaping radiation.
* Late positive contrast accompanies net inward work after about 695 at L=8 or 734 at L=12. The surrounding shells can pump the core. First negative central y for L=2,4,8,12 occurs at 639.25,686.5,759.25,absent through 760, respectively. First upward passage is 463.25,463.25,463.1875,463.1667. No converged late loss, bounded core or vacuum switch established.
* Exploratory curvature estimate uses C=−Δy/p on first sampled y>.25, then 32 C times the integral of y²√(2−y⁴)/4 over .25 to 2^(1/4) and 1 to that turn. For >2σ, >3σ and 2–3σ this gives .06473,.07594,.06285 at L=8 versus .06246,.07278,.06039 for 1−K−U at the first descending sample below 1. This proxy includes the initial mechanical deficit. It assumes constant C and conservative speed, with no interpolation.
* Replace disjoint spheres of radius R in a homogeneous control using the three disjoint densities. The assumed fraction 4πR³n(>1)/3 grows from .03350 at R=96 to .30289 at 200. The maximum ratio of mixed P to mixed E rises from −.9881 to −.8825 at L=8. This large cutoff bias, unmeasured overlap and omitted scatter preclude inferring a global equation of state.

## Scope and replay

Run bash replay.sh with Lean 4.19 and MATHLIB_ROOT or use --skip-lean. Both need bash, g++, Python, SciPy, NumPy, python-flint and z3-solver. Logs are exact comparisons on the reference environment. Peak.lean proves nine algebraic identities or bounds. Z3 checks four contradictions and two counterexamples. Arb at 128 and 192 bits encloses densities within (8.9,9.2), (4.5,4.9), (.8,.9) ×10⁻⁹ mI³ conditional on the given Kac–Rice formula. Expand W through degree 38, bounding the alternating tail by the first omitted term (decreasing subsequent terms for u≤3.6). Integrate the square polynomial with the uniform error bound. Enclose x by 8192 then 16384 rectangles to 14. Beyond 14 the erf term is bounded by x³ and the decaying corrections by x³, giving an integral bound 2(14²+2)exp(−98) before normalization. Arb also checks cell weights and rounded residuals. Neither the solver trajectory nor the Gaussian assumption is certified.

history.csv samples nominal spheres every ten units. In peak.log, peaks gives density, mean height, mean curvature and expected count per longest-wavelength cube (bg is a dummy normalization). run gives name,L,start,y,p,first upward,first negative (−1 absent),count,extrema,wall and all-cut residuals,final E₈,P₉₆. breath gives t,y,adjacent y outside 8,E₈,cumulative inward work,core excess. flow gives cycle start,total Fourier work,above-mass component,RK work. front gives launch,C,estimate,deficit. mix gives L,R,fraction and successive mean ratios from 380 in 50-unit windows (last through 760), then maximum instantaneous ratio.
