# How much memory survives thermal production?

[Design](plan.md) · [Thermodynamic input](../LAW-0243/thermal/README.md) · [Nonlinear inverse](inverse.py) · [Scores](inverse.log) · [Refinement](profile.log) · [Section measure](area/README.md) · [Later evolution](continuation.md)

**A single cold abundance cannot determine the scalar mass without a restriction on the initial state.** In particular, an incoming mode worth 3.29×10⁻¹² of the plasma density at 170 GeV can mimic the full abundance at 20 meV. That is a large cosmological assumption. Its projected cold energy is already about 96% of the desired final energy. The two contributions interfere. Their energies do not add.

## Transfer from the action

Use [LAW-0239](../LAW-0239/action.md) on its flat, homogeneous positive branch with conserved minimal matter. In natural units take M the reduced Planck mass, C=3M²m², r=ρ/C, F=(ρ−3P)/C, Y=R/(3m²), h=H/m, N=ln a, V=dY/d(mt). The temperature section is common to all trajectories when the fluid has a common adiabatic equilibrium history. Primes denote differentiation with respect to mt. The constraint and dynamical equations are

    (1+Y)h²+hV=r+Y²/4,   V′=F−Y−3hV,   h′=Y/2−2h².

Eliminating V gives Y_N=(r+Y²/4)/h²−(1+Y), h_N=Y/(2h)−2h. The two diagonal derivatives sum to −3 exactly. Thus the flow Jacobian scales as a⁻³, exactly as the entropy density s. **The two-dimensional area dY dh/s is invariant** while h>0 and the hypotheses hold. The [independent derivation from the reduced action](area/README.md) generalizes this to regular invertible f(R). Expansion damps a physical amplitude but need not erase its comoving initial data.

This is a result about an ensemble on fixed thermal sections. An incoming state selected by extra physics can still be sharp. For illustration take a prior uniform in this invariant area within a disk of four target energies in the endpoint coordinates below. The weighted annulus estimate in the independent derivation bounds the fraction landing within 2% of the target by .010001 at each tested mass. No distribution over primordial states has been measured. A selected phase has zero area and evades this argument. Entropy transfer from another component changes the result.

## Inverse experiment

Use the inherited [901-row thermodynamic interpolation](plasma.csv) from [D’Onofrio and Rummukainen](https://www.mv.helsinki.fi/home/rummukai/sm_data.txt). Those rows interpolate 24 simulation temperatures. [Shtanov](https://arxiv.org/abs/2409.05027) proposed thermal scalaron excitation and [discussed initial data](https://arxiv.org/abs/2207.00267). We test the nonlinear response for the stated preparation. The inherited inputs [heat.py](heat.py) and [rival.py](rival.py) fix units and plasma deformations. In particular their 3.91 entropy convention fixes the reference transfer to today.

Write p=Y−F. Remove the same slowly varying offsets p₀,V₀ as in the parent. The projected energy in units of the target is

    A²=[(p−p₀)² Φ^(−1/2)+(V−V₀)² Φ^(−3/2)]/k²,
    Φ=1+Y,     k²=4ρ_c,today s/(C s_today).

This small-oscillation projection and the endpoint subtraction are approximate. At 140 GeV set p−p₀=k Φ^(1/4) cos θ and V−V₀=k Φ^(3/4) sin θ. Evolve each coupled state back to 170 GeV, then forward. Independently evolve Y,h and a tangent matrix forward from the sampled minima. The [log](inverse.log) gives actual initial p,V pairs, maximum return errors below 10⁻⁷ and normalized area ratios consistent with unity. Angles parametrize allowed endpoints. They do not supply a physical phase prior.

| m (meV) | Outgoing A² for zero input | Least incoming A² found for unit output | Largest sampled incoming A² |
|---:|---:|---:|---:|
| 3.8280 | 4.274 | 1.114 | 9.203 |
| 4.3663 | 2.476 | .329 | 6.635 |
| 5.4316 | 1.000 | <10⁻⁹ | 3.984 |
| 6 | .647 | .0377 | 3.204 |
| 8 | .167 | .348 | 1.971 |
| 10 | .0514 | .597 | 1.503 |
| 20 | .000391 | .9633 | 1.043 |

At 20 meV one 512-angle witness has p=−1.14659×10⁻⁹, V=7.13697×10⁻⁹. The 128-point best grid value .963324 changes to .963317 on refinement. Parabolic interpolation near the fitted mass returned a spurious negative energy. We kept the raw diagnostic, used the parabola only to choose an angle and re-integrated it in [profile.py](profile.py). These are numerical witnesses. Global minima are unproved.

In a rigid rotation plus translation approximation the minimum is (√A²_zero−1)², by the triangle inequality. A cap of .01 on incoming energy then admits zero-input amplitudes between .9 and 1.1. The local baseline edges are 5.19 and 5.69 meV. This is a diagnostic of the assumed cap and isometry. The actual nonlinear map preserves weighted area, which does not imply isometry. At 20 meV the linear estimate .96085 differs from the nonlinear witness. At each of eight tested thermal prescriptions, including the baseline and compact pressure shifts, the least sampled input near 20 meV remains above .95.

## What interval can one defend?

Fix the incoming oscillation to zero, assume conserved entropy, no material subsequent excitation, the parent's endpoints and cold projection. Hold the baryon convention fixed. The [Planck base fit](https://arxiv.org/abs/1807.06209) gives Ω_c h²=.1200±.0012. The baryon denominator in the original ratio cancels exactly. Do not count its uncertainty twice. Use .1176–.1224 as a sensitivity window. The baseline local abundance crossing spans **5.408–5.455 meV**. The hull of the computed local crossings across ten specified profiles is **5.338–5.560 meV** or **35.49–36.96 μm** at unit speed. This is neither a joint confidence interval nor an exhaustive search for additional roots. One interpolant is already discrepant in sound speed. Compact variations are relative to a reconstructed baseline, without a guarantee of simultaneous lattice compatibility.

For the [statistical check](profile.py), the response derivative d ln abundance/d ln m is −4.58939 (−4.58933 with twice the step). Two compact pressure perturbations used as coherent temperature-dependent modes give signed log shifts a=.03292 and b=.003724 by half differences. Model their standardized coefficients as Gaussian with correlation ρ. Integrating these nuisance coefficients in a local linear model gives

    I_log m = 4.58939²/(.01²+a²+b²+2ρab).

With their amplitudes fixed to zero the information is 210625 (local width .0118 meV). For ρ=−.9,0,.9 the information becomes 21561,17588,14851 (widths .0370,.0410,.0446 meV). The priors are synthetic correlated scenarios. No plasma covariance was inferred. A free incoming quadrature with nonzero derivative spans the same one-dimensional abundance score and reduces profiled mass information to zero. The inverse states show the ambiguity beyond a linearized fit.

A 3.9301 entropy conversion instead gives 5.438 meV. A separate factor-two late dilution alone would move the local fit to 4.615 meV if the source and expansion were otherwise unchanged. Real entropy release can change both. The [continuation](continuation.md) tests the neglected excitation explicitly in two restricted histories. Those checks do not certify the narrow interval over all histories.
