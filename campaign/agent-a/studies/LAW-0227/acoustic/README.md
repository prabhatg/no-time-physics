# Does an equal initial potential preserve the third acoustic peak?

[Agent B #488, item 3c](https://github.com/prabhatg/no-time-physics/pull/488) · [Design](plan.md) · [Tilt test](tilt-plan.md) · [Calculation](peaks.py) · [All results](peaks.log)

**A constant gain fails this controlled comparison.** With pressureless hidden matter, the third-to-second compression power ratio is .91857. Multiplying gravity by 3.5 to match the initial potential with visible matter alone gives 1. Adding an instantaneous redshift term changes the ratios to .97783 and 1.01912. A free tilt can reproduce either ratio. These numbers describe a local toy model. They are not estimates of angular CMB peak heights.

## Model and controls

Use a Newtonian perturbation model with the homogeneous attraction subtracted and a fixed background held for an externally supplied interval T. Keep photon and baryon velocities locked, with fixed R=3ρ_b/(4ρ_γ)=1 and sound speed squared c_s²=1/[3(1+R)]. Let X=δ_γ/4=δ_b/3 and Y=δ_hidden/3. The visible Euler acceleration combines photon pressure with gravity, whereas the hidden component has no pressure. With τ=time/T, q=k c_s T, ρ_v=ρ_b+4ρ_γ/3, j=4πGρ_v T² and f=ρ_hidden/ρ_v, the linear equations for a gravity multiplier g are

    X″ + q² X = jg(X+fY),     Y″ = jg(X+fY),
    Ψ = −jg(X+fY)/[(1+R)q²].

The source follows from −k²Ψ=4πGg·3ρ_v(X+fY). Initial perturbations are normalized to X=Y=1 with vanishing derivatives. Actual amplitudes may be arbitrarily small. Hidden/baryon density 5 gives f=2.5. The two cases (f,g)=(2.5,1) and (0,3.5) match jg(1+f) at every k. This is a choice of normalization, not a fit to density data. The hidden mode grows over one interval and continues driving X during rarefaction. Without it gravity just shifts the oscillator frequency to √(q²−jg). In the stable high-frequency windows a shift of frequency by itself leaves all compression maxima at unit power.

At τ=1 maximize either X² or (X+Ψ)² in q∈nπ±π/3 for n=2,3. The latter is a diagnostic emission redshift only. Fix a common incident power by matching peak two. The held-out peak-three discrepancy is then the ratio discrepancy.

| j | Hidden X² | Gain X² | Hidden (X+Ψ)² | Gain (X+Ψ)² |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 |
| .2 | .96841 | 1 | .99388 | 1.00970 |
| .4 | .91857 | 1 | .97783 | 1.01912 |
| .8 | .76950 | 1 | .91436 | 1.03713 |

The primary j=.4 relative discrepancies are 8.86% and 4.22%. The zero-gravity control agrees exactly. Varying j changes the separation, so the gate requires fixed background scales. The two eigenvalues obey λ²−[jg(1+f)−q²]λ−jgfq²=0. The solution weights cos(√−λ₋) and cosh(√λ₊) to match X and X″ at zero. A separate four-dimensional matrix exponential checks the amplitudes to 10⁻¹¹. The maxima are numerical, using 401 points per window and local refinement. Arb separately encloses powers at fixed nπ. These are different targets from the shifted maxima.

## Which rivals survive?

* **Tilt.** The exploratory visible-only incident power (q/2π)^n with n=−.104578 matches the hidden redshift ratio within 10⁻⁸ after reoptimizing both peaks. Its second peak location differs by 1.160%, third by .472%. Compression alone gives n=−.214184 and position shifts 1.073% and .379%. This fit consumes the held-out amplitude, and the positions require an independent sound-horizon scale.
* **Gravity with memory.** Eliminate Y by a Laplace transform in τ at g=1. The exact right-hand side for X becomes j[s² X(s)+fs]/(s²−jf). SymPy verifies this against the original coupled equations. A gravity response with this time dependence and the same initial source duplicates every transfer function here. The extra pole and initial source carry the hidden degree of freedom. This is an equivalence of linear equations and does not supply a viable covariant theory.

## Statistical scope

For illustration only, grant N independent real zero-mean Gaussian mode readings at each of two fixed, predesignated peaks with variances P₂,P₃. For log P₂ and log(P₃/P₂) the Fisher matrix is N/2 times [[2,1],[1,1]], so the profiled information for the log ratio is N/4. With an arbitrary independent incident tilt the two powers cannot identify both the unknown tilt and a transfer-ratio change. Under the Gaussian model each mean square is P times χ²_N/N. Chernoff tails give a simultaneous 95% ratio multiplier interval [(1−d)/(1+d),(1+d)/(1−d)] with d=√[8 log(80)/N]<1. At N=10⁵ the planned intervals separate for compression only. At N=10⁶ they separate for both. Searching for peaks in noisy data would require additional uncertainty control. No modes or sky measurements are supplied.

The toy uses externally set duration, wavenumber, densities and an assumed background. It supplies no causal-count origin for them and admits a fundamental metric. Expansion, metric time derivatives, radiation driving in general relativity, neutrinos, diffusion, Doppler projection, recombination and line-of-sight integration are absent. These omissions preclude any 1% claim about real CMB measurements or even a robust prediction of the direction of the change in the sky spectrum.

Run `bash replay.sh` with the parent packages.
