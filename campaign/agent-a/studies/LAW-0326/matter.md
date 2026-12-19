# Matter, fluctuations and the missing curvature signal

[Matrix construction](chains.py) · [Singlet test](matter.py) · [Spectra](matter.log) · [Flat mass](mass.log) · [Boundary experiment](edges.log)

Use the open generators from LAW-0325, interval √2, unit coupling, bare mass .3. H=T+V+M combines hopping, electric energy and staggered mass. SU(2) is projected to the total Casimir zero sector before diagonalization. Under an imposed uniform logarithmic dilation s, T→exp(−s)T and V→exp(s)V. Thus P=−dH/ds=T−V. This is a material response along one axis. Using its value as total transverse pressure assumes an isotropic projection. A single oriented specimen has an additional anisotropic response.

Set r=H−E₀ and t=P−〈P〉₀. At g=0 the change in a nondegenerate first gap per unit coupling for both completions is −r₁²/2−r₁t₁₁. In all four tests the pressure agrees with the independent gap dilation derivative to 10⁻⁶ and both exchange slopes at g=10⁻⁵ agree to .00031. The eigenvalue checks concern finite matrices. The bare chain Hamiltonian, coupling and scale remain inputs.

| Chain | Sites | First gap | Stress contrast | Vacuum stress variance | Minimum scalar energy offset |
|---|---:|---:|---:|---:|---:|
| U(1) | 4 | 1.96635 | 1.50460 | .29240 | .58399 |
| U(1) | 6 | 2.10099 | 1.65008 | .39233 | .90237 |
| SU(2) | 4 | 1.84431 | 1.61330 | .48752 | 1.19332 |
| SU(2) | 6 | 1.98740 | 1.76093 | .65632 | 1.81694 |

## Why subtracting the mean is insufficient

If −r≤t≤r as quadratic forms and r has a vacuum kernel, then t must annihilate that kernel. Test a vacuum plus arbitrary multiple of an excited vector, or apply [Closed.kernel](Closed.lean). All measured variances are nonzero. This defeats the proposed sufficient condition for stability after subtracting only vacuum means. With two independent perpendicular copies, equal mean pressure still leaves 〈(P₁−P₂)²〉=2 Var(P). Omitting this anisotropy changes the weak energy by −g Var(P), equal to −.02625 for the six-site singlet at g=.04. The Fourier-mode response cannot be inferred by averaging orientations after scoring.

Adding dI to r, with d=max over signs of −λ_min(r±t), restores the bound. It changes the source. To see the consequence write t=r½ W r½ with W a contraction on the support. The expectation of (yt+ty)/2 is bounded in magnitude by ||r½ψ|| ||r½ yψ||≤〈r〉/b since y commutes with r and 0≤y≤1/b. Thus the [saturating model](response.md) has U₃≥r/3. This analytical operator argument uses a finite spectral decomposition. Lean verifies scalar pieces. At g=.04 the six-site SU(2) quadratic model has minimum −23.21, outside its weak range. The completed model has minimum −.000590 without the offset and +1.757 with it. Neither the offset nor b is derived.

There is also a measurement obstruction. [x,y]=g²[r,t]. A superposition of the vacuum and the most strongly coupled level with relative phase i gives |〈[r,t]〉|=.9220 in the six-site color case. Predictions of two separate phase probes need not imply one joint sharp classical metric reading. A noisy metric emulator of the recorded marginals is still allowed.

## Larger mass calculation

[Source](mass.py) · [Inherited points](parent-mass.txt). For the separate zero bare mass open U(1) estimator subtract the squared free finite-size gap from the squared interacting gap. At 24 sites the 2,704,156-dimensional half-filled eigenproblem gives .3166930 versus the Schwinger value 1/π, direct error −.508%. Linearly extrapolating in 1/n on 18,20,22,24 gives .3208307, +.792%, versus +.995% on 16–22. Older inputs were read from the logged nine-digit table. This is an estimator with fit-window dependence and no certified continuum error.

## Curvature and quantum state controls

[Code](edges.py) · [Protocol](B-plan.md). Apply the [Benincasa–Dowker operator](https://arxiv.org/abs/1001.2725) to one on an independent Poisson order. With interval size j and thinning ε use weights (1−ε)ʲ[1−2jz+j(j−1)z²/2], z=ε/(1−ε). The curvature estimate is −8nε[−1/2+εΣ weights] at the tip. The supplied density is n=4000 in ds²=−2(1−kuv)⁻²du dv. The analytic scalar curvature is 4k. Across 128 independent hosts at ε=.01 the estimates are −1.69±2.23 and 7.50±2.23 for 0 and 4. Larger thinning probabilities increased noise. All failed the uncertainty criterion. The radial calculation did not use this failed estimator.

For the SJ comparison, let D be the discrete Pauli–Jordan matrix. Replace the positive part of iD by S⁻¹(iSDS)₊S⁻¹ for positive diagonal S, preserving the commutator and positivity. The taper is confined to the outer 15% on each null axis. Reuse the central spacelike bins of #691 and cross-multiply estimates from two independent groups of eight hosts. The diagnostic is a finite weighted moment of correlations. It is not a renormalized local stress tensor.

| mL | Continuum sampled | SJ | Edge tapered | Paired difference ± jackknife SE |
|---|---:|---:|---:|---:|
| 2 | .74080 | .33411 | .18611 | −.14801 ± .00908 |
| 4 | .74062 | .96682 | 1.10507 | +.13825 ± .01719 |

The state near the boundary matters, but tapering worsens both errors. Changing mL at fixed n also changes resolution. A joint domain and density limit is still missing. No SJ stress is inserted into the shell to conceal this failure.

