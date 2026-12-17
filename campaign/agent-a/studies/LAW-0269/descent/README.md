# A small energy change causes a large phase error

**The first return is predictable to within one time unit in the saved examples. The subsequent amplification is not grid independent.** At L=40 the first mode loses .606, .341 and .152 radians across a long near-top excursion on 24³, 32³ and 48³. At L=56 even .242 rad changes a second-turn occupation estimate by a factor of 23. A more serious volume effect follows from an infrared singularity of the ideal first passage.

[Design](design.md) · [Extension](extension.md) · [Scattering and energy](descent.py) · [Log](descent.log) · [Timing and phase checks](check.py) · [Results](check.log). Run `bash replay.sh`. The input rows in [turns.txt](turns.txt) are columns 1 and 6 at s=760,768,776 of the named [LAW-0268 simulations](../../LAW-0268/lattice/README.md). The first minima were inspected before developing the infrared extension. No parameters were fit to them.

## Incoming vacuum and exact tail

Take the conservative positive-ray separatrix in the leading potential. Use s=mt measured from the outer turn, x=r/f, κ=k/m and e=16x′²+(1−x⁴)²=1. The two linear channels obey F″+(κ²+C)F=0, with C=x²(7x⁴−3)/4 for radial and x²(x⁴−1)/4 for angular. Set r₁=√8/x and a=32^(1/4). On approach dr₁/ds=−√(1−32/r₁⁴). Using t=√(r₁²−a²) gives ds/dt=−r₁/√(r₁²+a²), regular through the outer turn. The incoming tail clock R satisfies dR/ds=−1 and

    R=r₁−∫[r₁,∞] ((1−32/u⁴)^(-1/2)−1)du.

The code evaluates its hypergeometric primitive. For x≤.03, 0≤r₁−R≤11/r₁³. Thus C=−ℓ(ℓ+1)/R²+V, |V|≤1100/R⁶, with ℓ=2,1 respectively. The positive-frequency reference waves of unit incident amplitude are

    F₂=e^(iκR) [1+3i/(κR)−3/(κR)²],   F₁=e^(iκR) [1+i/(κR)].

At the launch surface use F/√κ and F′/√κ, rotating away one common phase. This gives the incoming covariance including the field-velocity correlation. With the exact tail basis the two-component coefficient generator has column-sum norm at most |V||F|²/κ by the Wronskian 2iκ. From infinity to R₀ at x=.03 the integral is at most

    1100 [1+3/(κR₀)+3/(κR₀)²]² / (5κR₀⁵).

Arb bounds this by 3.145×10⁻⁶ for κ≥.039. The error of the incident coefficients is at most the exponential of that bound minus one. Amplification or a cancellation can magnify a subsequent relative error. In the seven-mode comparison at κ=.05 to .90, moving launch to .015 changes the occupation by at most 4.49×10⁻⁷ fractionally. Tightening the integrator tolerance changes it by less than 10⁻⁸. The free asymptotic state here is the leading separatrix vacuum. This does not identify it with an inflationary state propagated across the entire history.

Use time reflection of the computed half-map to recover the full scattering without evolving through a second long tail. Equivalently the late occupation from the unit-amplitude incoming solution is n=[Re(F* F′) at s=0]²/κ². This follows by projecting onto the outgoing positive-frequency solution F*(−s) and its conjugate. The two calculations agree to machine precision in the seven-mode test. The softest direct matrix determinant check loses about .0008 through cancellation. The center formula avoids that particular subtraction.

## Why the infrared limit is anomalous

**Analytical asymptotic, checked numerically.** The zero modes normalized to R^(−ℓ) at the incoming end are ψ₂=x′/√8 and ψ₁=x/√8, from time translation and rotation. They are odd and even about the turn respectively. Put g=κ^ℓ F/[i^ℓ(2ℓ−1)!!]. At fixed s≤0, g and g′ tend to ψ and ψ′. Also ∫[−∞,0]ψg ds tends to half the total squared norm J=∫ψ² ds. The angular tail integral at nonzero κ is conditional.

For detail, the inverse-square Green function uses the regular and irregular solutions scaled to have limits proportional to R^(ℓ+1) and R^(−ℓ). Their Wronskian is constant in κ after scaling. From the explicit waves and their conjugates the regular and irregular bounds are constant multiples of U=min(R^(ℓ+1),κ^(−ℓ−1)) and W=max(R^(−ℓ),κ^ℓ). The small-argument regular bound follows by Taylor cancellation. Hence for u≥R the Volterra kernel is bounded by a constant times W(R)U(u). Since U(u)W(u)≤u, the integrated tail operator in the W-weighted norm is O(R⁻⁴). On a sufficiently distant half-line the Neumann series converges uniformly in that norm. The correction is O(W(R)R⁻⁴), and dominated convergence in each iterate gives the zero-energy solution with the specified asymptote. Differentiating at a fixed matching radius preserves the integrable majorant up to a constant. Continuous dependence extends this result to the turn. Up to R=1/κ the overlap tail is bounded by a multiple of R^(−2ℓ). Beyond it the radial integral is O(κ³). For the angular case the leading tail is proportional to κ∫[1/κ,∞]exp(iκR)dR/R=O(κ) and the remaining terms are absolutely O(κ).

The endpoint Wronskian ψg′−ψ′g equals −κ²∫[−∞,0]ψg ds. The incoming boundary term vanishes. At the turn either ψ or ψ′ vanishes and the other is nonzero. Consequently |Re(g* g′)|/κ²→J/2. The occupation therefore satisfies

    κ^(4ℓ−2) n → [(2ℓ−1)!!]⁴ (J/2)²,
    J₂=2^(3/4)√2 B(3/4,3/2)/64,   J₁=2^(1/4) B(1/4,1/2)/(4√2).

Arb gives .02569421463349 for κ⁶n_rad and .303843157115 for κ²n_ang. At κ=.0015625 the numerical values are .025694511 and .30383867. The beta integrals use ds=4dx/[x²√(2−x⁴)] on ascent. The radial energy per log interval is proportional to κ⁴n and diverges like κ⁻². On a periodic cube the formal sum scales as L² times ∑_{j≠0}|j|⁻⁵ by dominated convergence at fixed UV cutoff. This growth invalidates indefinite linear extrapolation. A finite-duration launch, expansion, constraints on the translation mode and backreaction can regulate it. The specific instantaneous .03 prescription already excludes the lowest radial mode for L above about 242, changing the ensemble as the volume grows.

## From a first pass to the next coherent return

**Numerical diagnostic.** The work lost to expansion at leading order is δ_H=96(H₀/m)∫x′²ds=1.73319×10⁻⁹. Treat the missing homogeneous energy as δ=δ_H plus the increment in fluctuation energy. The box evaluator reconstructs the prior half-space Gaussian draws, L, cut .9, seed 268 and initial frequencies. It evolves the discrete wavenumber 2N|sin(πj/N)|/L with componentwise sine. Compare outgoing and incoming quadratic energies at the same x=.03, including both Fourier signs. It omits the tiny uniform charge correction. The alternate incoming Gaussian is obtained by projecting the same draws onto the tail covariance. For the independent ensemble mean use 64(m/f)² κn/L³ per conjugate pair and species in the asymptotically free tails. The first shell carries 53–54% of this mean for the tested grids. At L=40,N=48 the tail mean is 5.9840×10⁻¹¹ versus 5.9886×10⁻¹¹ with instantaneous incoming amplitudes. The prior realization itself adds 5.749×10⁻¹¹. At L=56,N=32 it adds 1.092×10⁻¹⁰.

The conservative period at e=1−δ is 2π times ₂F₁(3/8,7/8;1;1−δ), by expanding the angular integral. The code uses the continuation about δ=0, retaining the δ^(−1/4) singularity. Predict the first inner turn at 92.85606+T/2. A direct homogeneous expanding integration without seeds gives 774.87749 at tight tolerance versus 774.87580 predicted. The integrated expansion is only 4.91×10⁻⁸ e-fold. The relative work defect falls from .000394 to .00000144 with tolerance refinement. Omitting the tiny work entirely would predict infinite dwell.

| L, N | Predicted inner turn | Quadratic fit to three stored samples | First mode phase error | Radial occupation at next outer turn | Continuum frequency at same dwell |
|---|---:|---:|---:|---:|---:|
| 40,24 | 769.36 | 769.31 | −.6064 | 1,771,243 | 637,665 |
| 40,32 | 769.33 | 769.29 | −.3412 | 1,331,065 | 653,297 |
| 40,48 | 769.32 | 769.28 | −.1517 | 957,635 | 659,280 |
| 56,32 | 764.52 | 764.31 | −.2420 | 296,194 | 6,845,316 |

The final two columns propagate the first-shell initial Gaussian covariance to the outer turn and then across a conservative full cycle at the inferred energy using the regular orbital angle. The phase column is the free dispersion contribution (κ_grid−κ)T. The actual transfer retains the time-dependent curvature. Tolerance refinement changes these second-turn occupations by less than 2×10⁻⁸ relatively. The abrupt energy update, neglected nonlinear evolution, absence of continuous redshift in the mode equations and changes in random realization across boxes limit physical accuracy. The first-turn timing difference of five cannot itself explain hundreds of units of onset delay. A coarse grid changes coherent amplification even at almost identical dwell. A useful rival test keeps the same random phases but uses a spectral Laplacian, then varies L with nested physical modes and recalibrates the infrared state.

The first-turn and shell records require an externally specified m to convert durations and independent physical box and wavelength calibration to infer length. A metric giving identical records is still allowed.
