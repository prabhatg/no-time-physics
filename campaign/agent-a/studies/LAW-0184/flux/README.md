# Strong-field challenge after review #401, item 6

**The fixed electric winding ensemble of the pure ring does not survive mobile charged matter.** An elementary charged hop wrapped around the compact transverse link changes its electric quantum by one while obeying Gauss's law. We calculate the leakage in a small interacting Hamiltonian with all neutral spinor states and a separate projected magnetic stiffness with the full four-component Wilson determinant. Neither gives an equilibrium electric propagation slope on an isolated ring at externally chosen flux.

[Initial question](design.md) · [Cutoff challenge](extension.md) · [Quench](ring.log) · [Magnetic check](magnetic.log) · [Proof scope](Sector.lean)

## Why the earlier measurement changes

In the [LAW-0183 ring](../../LAW-0183/widths/README.md) let Eⱼ denote the integer electric quantum on the single periodic transverse link of angle θⱼ at site j. Let P=ΣEⱼ. The transfer's magnetic moves shift adjacent E's in opposite directions, conserving P=NF exactly. Give the matter unit charge in this convention. Its transverse Wilson term contains Tⱼ exp(iθⱼ) and the adjoint. With [E,exp(iθ)]=exp(iθ), their commutators with P have opposite nonzero signs. They connect different matrix elements, so cannot cancel as operators. The Gauss divergence of a self-link vanishes. This obstruction persists with heavy carriers at nonzero hopping. In a half-angle convention the hop changes P by two, preserving a parity in this reduction. On a larger periodic transverse circle a charged path round the circle also changes electric winding. We do not assume a conserved P for the parent's C* boundary.

Conditioning the state once at P=NF gives an initial-value problem. Projecting at every infinitesimal step instead removes the offending hops from the Hamiltonian. A source −λP can bias the mean but commutes with P and cannot restore the conservation law. At fixed mean, source work and noise enter. A compensator maintaining each individual flux sector must exchange winding with the sample and needs its own evolution. Pure fixed-sector slopes cannot be continued by just changing the sea determinant in that sector.

## Quantitative quench

[ring.py](ring.py) uses N=3, one two-component Wilson spinor per site, m=.1, unit spacings, periodic longitudinal links Uⱼ raising Lⱼ by one, a=8 asinh(.10652/2), β=σ₃, αₓ=σ₁ and αᵧ=σ₂. The Hamiltonian is

$$
H=a\sum_j(|E_j|+|L_j|)-2\sum_{j,n>0}\frac{e^{-an}}{n}\cos[n(\theta_j-\theta_{j+1})]
+\sum_j c_j^\dagger (m+2)\beta c_j
-\frac12\sum_j\left[c_j^\dagger(\beta+i\alpha_x)U_j c_{j+1}
+c_j^\dagger(\beta+i\alpha_y)e^{i\theta_j} c_j+\mathrm{h.c.}\right].
$$

This takes the logarithms of the pure electric and magnetic weights and adds the generators. The magnetic series follows by expanding log(1−2 exp(−a) cos θ+exp(−2a)). Replacing the earlier discrete transfer product by a continuous Hamiltonian changes the theory even before adding the sea. The spinor model is a reduced test, with one transverse site and no third spatial direction.

Use the full neutral Fock sector at half filling, including all pair excitations, constrained by Lⱼ−Lⱼ₋₁=nⱼ−1. A longitudinal hop raises the starting link and transports one particle to its starting site. Both divergences change correctly. Truncate |L|≤C and |E−F|≤R without wrapping. All magnetic moves up to 2R enter. The largest projected basis has 117,128 states. Initially fill the lower local β orbital at every site with L=0 and E=F everywhere. This is a preparation, not the interacting vacuum. Each winding orientation on each site produces two orthogonal states of amplitude magnitude 1/2, leaving the P subspace. Thus

$$
\Pr[P(t)\ne NF]=\|(1-\Pi_{NF})H\psi\|^2t^2+O(t^3)=3t^2+O(t^3).
$$

The externally loaded field costs aNF above F=0 before any support term. The quench conserves norm and the total energy of the projected Hamiltonian. A second preparation raises E₀ by one with probability ε. This adds mean work εa for F≥0, supplied by the launcher. Read the derivative in ε of the real k=2π/3 Fourier mode E₀−(E₁+E₂)/2, initially one. Compare with the same quench with no fermions.

| F | Probability outside initial P at t=.25 | Mean P−NF | Fourier response | Pure response |
|---|---:|---:|---:|---:|
|0|.157254|0|.998271|.998779|
|2|.156779|−.001541|.999372|.999385|
|5,10,20|.156779|−.001545|.999421|.999432|

These C=2,R=5 numbers illustrate sizable sector mixing even with little mean discharge. The leakage changes by <.0001 going from R=4 to 5 at fixed C=2 and t=.25. The high-field agreement at F≥R is forced by the cutoff, since |F+d|−F=d for every retained deviation d. There is no inference of physical saturation. At t=1, F=20, the response changes from .930 to .973 with that cutoff increase, much more than the change from removing the sea (.973 to .978 at R=5). The probability on a transverse cutoff edge still exceeds .05 in the pulsed state. The predicted appreciable late sea effect is unresolved. See all starts, orbital counts, cutoff diagnostics and pure totals in [ring.log](ring.log). A sector exit does not by itself measure a wave speed.

## A held magnetic background instead

[magnetic.py](magnetic.py) fixes φ=2πF/L² in xy on a periodic L×L×N_z×L box, with time antiperiodic for the fermion. It uses Uᵧ=exp(iφx) and Uₓ=exp(−iφLy) on the boundary x=L−1. All plaquettes are checked. For a unit-charge Wilson operator D at m=.1 use the second variation of −log det D. The exact finite matrix includes every fermion mode. Fourier transform z and Euclidean time only. Opposite z momenta give the same trace by reflection. For a perturbation on y links, V and W denote the first and second link derivatives of D and S its inverse. The curvature per volume is the trace of S V(q) S V(−q)−S W(0) divided by volume. Define

$$
K_i=K_i^{\rm face}+\frac{\Pi(2\pi\hat i/L)-\Pi(0)}{4\sin^2(\pi/L)},\qquad i=x,t .
$$

The same uniform source is subtracted for both, canceling the seagull and any uniform holonomy curvature. This projects a finite-momentum gradient, not the full response matrix. With b=cosh a the local terms are (b cos φ−1)/(b−cos φ)² for x and 1/(b−1) for time. On an auxiliary L=3 system central finite differences on the full determinant independently check spatial and temporal contractions. For the parent's half-unit face use the curvature at φ/2 with b replaced by 1+(b−1)/4 and divide by four. A periodic uniform lift is available only for even F. This remains a periodic control.

The square root of Kₓ/Kₜ is a projected slope proxy only if the gradient coefficients describe a local, stable, isolated mode. Negative Kₓ invalidates that reading. The external field and holonomies are prescribed. There is no average over compact gauge fluctuations or test of excited-state mixing here.

| F on 12⁴ | Bare Kₓ | Fermion addition to Kₓ | Addition to Kₜ | Bare slope | With determinant |
|---|---:|---:|---:|---:|---:|
|0|10.86185|.03391|.04083|1|.99968|
|2|9.56457|.02486|.02983|.93838|.93832|
|5|4.93780|.01659|.02534|.67424|.67459|
|10|−.29713|.00803|.02001|unresolved|unresolved|
|20|−1.47651|−.00003|.01437|unresolved|unresolved|

The determinant changes no sign in [the tested rows](magnetic.log). The near-unity zero-field value reflects the different temporal boundary. At fixed F=5 the projected spatial curvature changes sign between 8⁴ and 12⁴ as the flux per plaquette decreases. This scan cannot determine a universal magnetic instability. The half-angle comparison gives .93969 at F=2 on 12⁴. Magnetic flux through a plane is a different preparation from electric line density.

**Replay and scope.** Run `bash replay.sh` for hashes of the two protocols, six Lean identities, six Z3 checks and row assertions. Run `bash replay.sh --full` to regenerate both numerical logs too. Formal checks concern flux moves, Gauss increments, a commutator matrix element, a truncation identity and the periodic lift. External evolution, site count, source preparation and magnetic area all enter explicitly. Neither duration nor distance emerges. A fundamental metric remains possible.
