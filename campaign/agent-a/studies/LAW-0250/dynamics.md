# Vacuum excitation and return of work

[Protocol](plan.md) · [Signed evolution](vacuum.cpp) · [Grid](grid.py) · [Output](grid.log) · [Trajectory samples](path.csv) · [Sections](sections.csv) · [Spectrum](spectrum.csv) · [Extension](extension.md) · [Resolution](refine.log) · [Wider band](wide.log) · [Cold and pivot diagnostics](observables.log)

## Action and initial state

Adopt signature (−+++), ℏ=c=k_B=1, expanding flat Jordan FLRW in 3+1 dimensions. The action density divided by √−g is

    M²[R+R²/(6m²)]/2 − (∂φ)²/2 − A(1−φ²/(4M²))² − X²/4 − φ X X̃/(4f).

X denotes the field strength of a hidden Abelian gauge field. The axial term is topological for fixed φ and contributes no separate metric stress. This leaves the radiation trace zero at tree level. Charge, gravitational anomalies, visible mixing and loop corrections are absent in the primary run. The potential explicitly breaks the shift symmetry. A compact axion would require a construction for its field range. The ratio 2M/f is free. The two helicities follow the established [axial instability](https://arxiv.org/abs/1110.3327). Delayed [backreaction](https://arxiv.org/abs/2002.02952) and [nonlinear lattice effects](https://arxiv.org/abs/2411.16368) are known. We ask about a low inflation scale and simultaneous curvature forcing, energy reversal and charge constraints.

Use M=2.435×10¹⁸ GeV, A=(1500 GeV)⁴ and m=5 meV. Set r=f/M, u=√(A/3)/(Mm), x=mt_J, h=H/m, N=ln a, q=φ/(2M), l=q′, U=u²(1−q²)², K=2l²/3, Y=R/(3m²), V=Y′, C₀=3M²m². Prime denotes d/dx. Initially N=0, q=10⁻¹⁶, l=u q(√21−3)/2, Y=4u², V=0. Evolve the cold fields to q=.01 and prepare free conformal vacuum there. This preparation surface is supplied. It discards possible production before that surface. Starting at .005 challenges the choice. No field or gravitational coordinate or velocity is reset. There is no input bath, dissipation constant or prescribed time profile.

For each comoving mode let p=k/(am), σ=±1 and z=√(2k) X_k for the transverse vector potential, P=z′/p. Initialize (z,P)=(1,−i), with arbitrary omitted common phase. The equations are

    z′=pP,       P′=(2σl/r−p)z,      n=(|z|²+|P|²−2)/4,
    dμ=m⁴p⁴ d ln k/(2π² C₀),          b=Σ∫ n dμ,       W=Σ∫ σ Re(z P*) dμ,
    q′=l,        l′=3u²q(1−q²)−3hl−3W/(4r),       b′=lW/r−4hb,
    Y′=V,        V′=4U−2K−Y−3hV,     (1+Y)h²+hV=U+K+b+Y²/4.

Use the positive root. The axion kinetic trace is negative. The signed power in b is exactly the loss from U+K. The h constraint and Hubble dilution are evaluated on the same state. The composite quantum expectation drives only the homogeneous classical fields. At fixed l a mode is tachyonic if 0<p<2σl/r. No decay into hard particles is implied by this linear condition.

## Controlling the numerics

* The Wronskian gives Im(z*P)=−1. Evaluate n as |z−iP|²/4 to avoid cancellation. The constant subtraction removes the free zero point. This finite Hamiltonian calculation does not implement adiabatic UV renormalization or a continuum semiclassical stress. Subsequent work should include local counterterms and gradients. Large occupations lose Wronskian digits, so the calculation cannot recover small squeezed quadratures by subtracting large numbers.
* Split each step into half an axial interaction, free propagation, and the remaining half interaction. In the interaction z,N are fixed, Z=Σ∫|z|²dμ and W′=2lZ/r. Thus l″=−3Zl/(2r²). Solve the sine and cosine evolution exactly, shearing P by 2σz∫l dx/r. The middle step integrates the background and redshift by RK4 and rotates each pair by its integrated conformal phase. The accumulated continuity residual |Δ(U+K+b)+∫h(6K+4b)dx|/u² stays below 10⁻⁹ on the primary reciprocal runs. Omitting the recoil already costs .01027 of A at the passive control stop. Small conservation error alone cannot certify phase accuracy.
* The exact mode identities give |Re(z P*)|≤2√(n(n+1)), hence arsinh√n≤∫|dq|/r starting from vacuum. The extension at n=0 follows by continuity or bounding √(n+δ) before taking δ to zero. For variation ≤1 and N≥46 in the primary band, integrate over both helicities to get ρ_X≤(100m)⁴sinh²(1/r)/(4π²). At r=.02 this is below 2.11×10⁻⁹ A. Repeated oscillations can escape the variation premise. [Arb](check.log) checks this bound and fixed p,d=2σl/r controls. In an interval of length 4 with d=1 the exact occupation is sinh²(4√(p(1−p)))/(4p(1−p)) with its oscillatory continuation and value 4 at p=1. The scaled absolute splitting error at 128, 256 and 512 steps is below 61 for p=.5,1,2. A trial ceiling of 50 failed at threshold. These are fixed-mode tests only.
* Primary logarithmic midpoints cover .003≤k/(m exp(46))≤100. Refine 192→384 modes per helicity and .04→.02 maximum step. Also cap the redshift phase by .6→.3. [Second grid](refine.py) separates timestep and mode-count changes. [Wide grid](wide.py) allows higher comoving modes to enter as vacuum when physical p first drops below 75 or 150 at a step boundary. The upper comoving limit changes from 10⁷ to 10¹². Admitting modes is an alternative effective preparation. A fixed band redshifts through the instability, and simply doubling its sampling cannot replenish it.
* grid.log uses every full step for extrema and counts each downward passage through the benchmark. The reported xexit is the first downward acceleration event, to step precision. No claim about permanent deceleration. The first threshold x1e-4 is ρ_X/A=.0001. A missing event gives −1, except xpeak=0 for the null. sections.csv samples about every .25 and can miss the true peaks. path.csv is a further subset. spectrum.csv gives final occupations. All times, momenta, occupations and density ratios are diagnostics of the regulator.

## What actually travels through the energy threshold?

Define T_eq=(30ρ_X/(106.75π²))^(1/4) solely as an energy-density scale. The tested fraction is ρ_X/(ρ_X+ρ_φ), excluding purely gravitational energy. There is no equilibrium temperature or entropy history for a freely squeezed state.

| f/M | Refined max ρ_X/A | Peak equivalent GeV | x at exit | Downward 170 crossings | Best vector fraction there |
|---|---:|---:|---:|---:|---:|
| ∞ | 0 | 0 | 433 | 0 | — |
| .1 | 2.24×10⁻⁵⁵ | 1.34×10⁻¹¹ | 433 | 0 | — |
| .04 | 6.19×10⁻³⁷ | 5.46×10⁻⁷ | 433 | 0 | — |
| .02 | .00011893 | 64.35 | 433 | 0 | — |
| .01 | .025113 | 245.29 | 433 | 1 | .8755 |
| .005 | .12131 | 363.64 | 623 | 3 | .6072 |
| .0025 | .07011 | 317.07 | 529 | 5 | .8048 |

None passes the 99% cooling test. At r=.01 the sampled forward and returned work by x=1400 are .07138 A and .02402 A. These integrate their local positive parts without a volume weight. They cannot be subtracted to predict the final energy without redshift. Reversing the coupling exchanges helicities leaving the history unchanged. At 768 bins and .01 maximum step the same peak is .025119 and the cooling fraction .87536. The final rolling fraction varies substantially, so late phase and yield are unreliable. At .02 the initial coarse-to-fine peak differs by 1.44%, failing the 1% criterion. The next 768-bin refinements give .000118923 and .000118929. No precise interpretation of tiny null-level occupations is warranted.

**The strongest coupling exposes a regulator failure.** At .0025 admitting higher comoving modes moves first exit from N=54.18 to 62.31. The two wide launches agree within .001 e-fold, with seven cooling crossings and best fraction about .5855. The fixed-band prediction fails this challenge even though its initial resolution check looked good. At .005 the exit difference is under .01 e-fold for the tighter admission control. At .01 the maximum vector fraction approaches one between crossings but does not stay there.

## Missing entropy and perturbations

For two free polarizations with physical wave number ≤P_max the density of oscillators is D=P_max³/(3π²). The entropy of a reduced oscillator at fixed n is bounded by the geometric distribution, giving s_mode≤1+ln(1+n). Write ln(1+n)≤ln(P_max/p)+ln(1+pn/P_max) with physical p in this paragraph. Average the first term over p²dp, obtaining 1/3. Apply Jensen to the second. By subadditivity

    s_X ≤ D [4/3+ln(1+ρ_X/(D P_max))].

At the 170 GeV equivalent and N≥46, P_max≤100m in the primary band. Even this entropy capacity is below 2.11×10⁻³⁶ of the benchmark bath entropy. At a 1 GeV upper momentum the ceiling is 4.24×10⁻⁹. For two unrestricted thermal polarizations the maximum ratio at equal energy is (2/106.75)^(1/4)=.36997. The full squeezed state in a prescribed homogeneous background is pure. Opening many new modes and species through scattering is essential. The result says nothing against a real interacting cascade.

[Conditional diagnostics](observables.py) assume instantaneous sharing only to normalize a proxy. At .01 and x=1400 the simple free norm C₀(Y²+V²+3hYV)/(4s_eq) gives 2.43×10⁸ times the target .4374643 eV, versus 2.17×10⁸ coarse and 2.13×10⁸ in the extended coarse run. Subtracting the instantaneous field trace at .005 changes the proxy from 400 to .032. There is no reliable late abundance on these paths. The corresponding single-source power at .01 is roughly 5×10⁻⁴⁵ with n_s=4−√21. The [plasma fits](scale/README.md) are a different action.

As a separate-universe diagnostic vary ln f by ±.0005 and ±.001. The expansion response on U+K+b=.006u² is 2.079 to three decimals on the finer calculation. It varies between .568 and 2.197 on other sections. The fractional response of the radiation share per unit expansion response is .87 there, a warning about relative perturbations. This is neither the final curvature transfer nor a cold isocurvature spectrum. Treating the .006 section as final and setting f∝exp(σ/F) would require F≈3.85 eV to match 2.1×10⁻⁹ from H₀/(2π) fluctuations. For a local coefficient (φ−φ₀)/f(σ) the absolute ratio of forces from X X̃ on σ and φ is |φ−φ₀|/F. No offset can keep it small across q=.975 to 1.075. At one endpoint it exceeds 6×10²⁵. This defeats a uniformly weak spectator assumption for the coupling gradients. The actual impulse depends on the overlap with the burst. See [independent timing test](light/README.md). Finite-k metric and scalar perturbations remain open.
