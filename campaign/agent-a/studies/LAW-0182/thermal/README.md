# A static gap coexists with a massless film wave

See [the B extension](bulk-results.md) for the finite-strength bulk pole, the fixed-side thermal rival and added checks.

Independent internal challenge to the [study](../protocol.md). See [frozen predictions](protocol.md). Run `bash thermal/replay.sh` at study root. All inputs are synthetic. These are weak-field and free-fermion reductions at the same m=.1. No inference of a compact phase, interacting dispersion, confinement, emergent metric or observed temperature follows from them.

## Static rival

Write A=L², T=1/Nt, d=4∑ sin²(kᵢ/2) in the two periodic spatial directions. K=1/[cosh(8 asinh(m/2))−1]=12.34507 is the face Hessian. The grounded temporal potential has Dirichlet inverse response K(d+DᵀD) where D takes normal differences with endpoints set to zero. Its first interior layer response is

    K G₁₁ = (2/W) ∑_{j=1}^{W−1} sin²(πj/W)/(d+νⱼ)
    νⱼ = 4 sin²(πj/(2W)).

Thus even at zero carrier density the axial inverse decay length at large separation is 2 asinh(√ν₁/2), equal to 1.31696 and .96242 at W=2,3. This describes the infinite-plane Green function at fixed width. W=2 gives precisely 1/(d+2) after scaling by K. All static two-point data there can come from a single massive scalar on the plane. A width-independent scalar misses K G₁₁(0) rising from .5 to 2/3 at W=3. If continued with a unit isotropic time derivative, that scalar gives first axial energies 1.76275 and 1.56680 at L=4,6. The TEM wave gives 1.31696 and .96242. The scalar alone lacks the TEM channel. A separate massless field could restore it. Distinguish the operators before interpreting a gap.

## Thermal challenge

[film.py](film.py) builds the spatial curl matrix and checks gradients and spectra on 20 combinations. At nonzero k, 3W−2 link components lose W−1 gauge directions. The remaining normal constant link gives d and every Dirichlet eigenmode contributes d+νⱼ twice. At k=0 the normal constant is harmonic. For each positive eigenvalue λ use E=2 asinh(√λ/2) and sum E/expm1(Nt E) per area, with ground energy subtracted. The harmonic mode is omitted. Separately treating the uniform through-angle as a free periodic rotor gives inertia K A/W from the minimum-action normal profile, integer energies n²/(2 inertia) and mean energy per area near T/(2A). At L=4,Nt=12 this is .002604, dwarfing the oscillator contributions. This diagnostic assumes a quadratic periodic rotor and ignores defects and other winding sectors. It is not included in the oscillator results.

For LT≫1, WT≪1 a single linear branch gives ∫ d²k E n_B/(2π)²=ζ(3)T³/π. For LT,WT≫1 the normal mode density W/π and two polarizations give Wπ²T⁴/15. The order of limits matters.

|Nt|W|L|oscillator U/(A T³)|U/(A W T⁴)|
|---|---|---|---:|---:|
|12|2|4|.000119|.000712|
|12|2|6|.001842|.01105|
|12|3|4|.002096|.00838|
|12|2|∞|.391031|2.34618|
|12|3|∞|.391619|1.56648|
|32|2,3|∞|.383762|6.14019, 4.09346|
|32|2048|∞|42.3702|.662035|

The frozen Nt=32 tests pass with relative errors .297% film and .617% bulk. Nt=12 has discrepancies above 2% even at infinite area. The primary small volumes cannot estimate either continuum law. [film.log](film.log) includes 40 versus 64 point Gauss quadratures on each axis and intermediate widths. The grid difference is a resolution check, with no rigorous error bound.

## Mobile matter and screening

For n=W−1 layers let S be the truncated forward shift. Set B=(4+m−cos ky−cos kz)I−(S+S†)/2 and C=σ₁(S−S†)/(2i)+σ₂ sin ky+σ₃ sin kz with implicit spin and layer identities. [fermion.py](fermion.py) diagonalizes the free one-step transfer

    Q = [[B⁻¹, −B⁻¹C], [−CB⁻¹, B+CB⁻¹C]].

For signed e=log eig Q, sum |e|/(1+exp(Nt |e|)) per area. A uniform chemical potential with open flux to the ground gives χ=Nt ∑ f(1−f)/(An) with f=logistic(Nt e). Both signs are included. Infinite bulk on the same discretization gives χ=.00223116 per site using four states with B=1+m+∑(1−cos kᵢ) and 4 sinh²(E/2)=((B−1)²+∑sin² kᵢ)/B.

|W|gap|χ / infinite bulk L=4|L=6|L=64|
|---|---:|---:|---:|---:|
|2|.741937|.1848|.0880|.04739|
|3|.544514|.9806|.4474|.17238|
|4|.434613|2.424|1.092|.33346|

**My <1% prediction failed** even at L=64. The gap alone misses the per-site density of low states. At L=4 the zero planar momentum alone contributes approximately 4 Nt exp(−Nt gap)/(An), already .00041 at W=2. [fermion.log](fermion.log) retains all failures.

Probe the normalized lowest normal sine H at constant planar profile or √2 cos(2πy/L). For Q(t)=exp(tH/2) Q exp(tH/2), differentiate log det(1+Q(t)^Nt)/(A Nt) twice. Eigenvalue perturbation gives diagonal derivatives e′ᵢ=Hᵢᵢ and e″ᵢ=∑ⱼ≠ᵢ coth((eᵢ−eⱼ)/2)|Hᵢⱼ|² in a basis resolving degeneracies. Pairing indices yields weights (fᵢ−fⱼ)coth((eᵢ−eⱼ)/2)/2 times |Hᵢⱼ|²/A, with equal-energy weight Nt f(1−f). Replace f by the positive-energy indicator for vacuum subtraction. A uniform H recovers χ after normalization and has zero vacuum term. L=4 central differences with step .001 agree within 1e−6 both on Q and in an additional [direct Wilson determinant](direct.py) test with opposite source factors on temporal hops.

At W=2,L=4 first momentum the projected response .012230 contains .012090 vacuum polarization. At zero momentum χ/[K ν₁] is only .0000167 there and .000177 at W=3,L=4. Thus the predicted reduction in χ relative to bulk failed while geometric screening dominates the free static comparison. These ratios compare quadratic coefficients for a unit source. The test lacks the full fluctuating gauge measure and cannot establish a Debye pole.

[Z3](guards.py) checks 12 reduced algebra cases including three feasible controls. Its scope excludes spectral numerics. Temporal periodicity, transfer spacing, lattice separation and grounded planes are inputs. Neither physical duration nor physical distance is derived here. A fundamental metric realizing the same records remains possible.

## Replication boundaries

Independent internal evaluator given the design, earlier thermal material and primary dimensions. This calculation used its own matrices and no Monte Carlo output. The additional direct test uses the same spin convention. `compare.py` permits 1.2e−5 relative or 1e−10 absolute roundoff on printed floats across platforms, exact categorical verdicts. Solver domains are real polynomials. Explicit witnesses for the first two feasible cases are d=k=0, r=x=1/2, y=2/3, u=1/3. For one-temperature matching take a=b=t=1 in dimensionless units. See parent environment for dependencies. The supplementary direct evaluation and comparisons beyond the frozen cases are exploratory.

Input units set the link spacing, transfer step, charge, ℏ and Boltzmann constant to one. Grounded conductors fix the phase and accept flux. Thermal preparation and maintaining this boundary are external costs absent from the oscillator sum. An observer would need access to potential response at the first layer and to a separate through-angle correlation, plus controllable width for the second static test. These records are model targets. The strongest remaining test is joint interacting static response and charge transport as W grows at fixed low momentum, followed by taking momentum to zero. A residual gap in the through-angle channel or lost charge overlap defeats extrapolation from this spin wave.

Formal cross-check with Lean 4.19.0 from this directory, `lean Thermal.lean | diff -u Thermal.log -`. The theorems `Thermal.doubling_discriminates` and `Thermal.second_layer_increases_response` prove the power-law and layer comparisons on nonnegative integer data after clearing denominators. The assumed scaling exponents, positivity of the neighbor contribution and translation to real thermodynamics lie outside this proof.
