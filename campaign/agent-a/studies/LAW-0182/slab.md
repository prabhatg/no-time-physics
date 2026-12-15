# How to give a mobile charge measurable momentum

## Remove the pin, retain the compensator

An infinitely heavy pin is a bad reference for **total** momentum. Translate an immobile source at 0 to each R, write $H_R=U_R H_0 U_R^*$, and restore translations by summing the orthogonal pin sectors. Every momentum k then contains a copy of the full fixed-pin Hamiltonian. The isometry
$$
 (J_k v)_R=|G|^{-1/2} e^{ikR} U_R v
$$
has that translation character up to sign convention. Its inverse on that character is evaluation at R=0 times $\sqrt{|G|}$. The direct sum intertwines each $J_k$ with the same $H_0$. All total momentum thresholds are equal even for a mobile particle. If one instead keeps just one pin location there is no translation symmetry and Fourier labels describe overlaps. Relative motion is still measurable. [Finite control](charge/README.md). Lean checks the abstract intertwining implication given its hypotheses.

Use x=0,W ideal grounded planes. Fix tangential links on each plane to one, restrict gauge transformations to identity there. Integrate all normal links. Interior sites carry the same Wilson action with onsite $4+m_f$ and omitted outer hops. Keep y,z periodic with size L, gauge time periodic with T=12 and fermions antiperiodic. The boundaries absorb flux, with Gauss projection on interior sites. They are ideal external supports without a dynamical battery. The positive-transfer factorization still works with the missing hops and the restricted projection. The spatial Wilson block stays positive by the contraction bound on truncated shifts. The finite-volume state is the normalized thermal trace including the determinant.

A Wilson line to the left wall times the spinor on layer 1 is invariant and translates in y,z. Set all normal links except the last to one by an interior gauge transformation. The last carries the through phase θ. The two dressings reduce to $ψ$ and $e^{-iθ}ψ$. Every face depends only on differences of θ and the Wilson matrix has no link to the walls. The shift θ→θ+constant is an exact symmetry. Integrating that shift kills the cross correlator. The two dressings have distinct boundary charges. At W=2 reflection equates their averaged autocorrelations. W=3 gives no such equality for the same source layer.

The transverse electromagnetic (TEM) candidate uses $\sin(θ_{u+i}-θ_u)$, where i=y,z. Project onto the normalized forward gradient in spatial Fourier space. This is the normal polarization of a wave travelling along the wall. Reflection exchanges the plates and reverses θ. The interior tangential curl averaged over layers is even. The mixed linear response between these channels is zero in the symmetric ensemble. [bounds.py](bounds.py) pairs reflected fields, checks the inverse transformation and determinant, and gets zero even when the raw mixed sample differs by two nominal errors. Thus a wave here need not transmit the static interaction of charges on a layer.

## The price of the wall

Put θ/W on every x link in the quadratic action. The cross terms between its gradient and normal differences of tangential potentials telescope to the fixed boundary difference zero. The TEM stiffness is K/W. The static potential kernel on layer 1, before dividing by K, is instead
$$
 G_{11}(d)=\sum_{j=1}^{W-1}\frac{(2/W)\sin^2(πj/W)}{d+4\sin^2(πj/(2W))},\qquad d=4\sum_{i=y,z}\sin^2(k_i/2).
$$
At W=2 this equals $1/(d+2)$. A massless TEM and a finite static range coexist even with zero material screening. The [thermal challenge](thermal/README.md) gives an exactly matching massive scalar rival. Increasing W with the charge still at layer 1 leaves an image charge. The next test must move the charge **into the middle** as W grows. The [gravity analysis](gravity/README.md) treats the support stress.

In the dynamical .10652 run the Polyakov line mean on layer 1 is .78795 ± .00227. The static estimator $\log[\langle P(0)P(r)^*\rangle/\langle\operatorname{Re} P\rangle^2]/12$ reads .00790 ± .00037 and .00187 ± .00029 on axial separations 1 and 2. Fourier values at zero, axial, diagonal are .10550, .06809, .05316, compared with the Dirichlet shape (.5,1/3,.25) divided by the measured temporal h=5.105. Agreement with a short-range shape over these momenta leaves the asymptote unidentified.

## Sampling, rejected start and rerun

[First protocol](protocol.md) · [implementation](stream.md) · [raw scores](score.log) · [extension](extend.md) · [B target](phase.log). The mass labels 1,4 in the original streams mean .1,.4. Temporal, y and z flux diagnostics are twists of x-normal faces. The periodic bulk uses every plane. The m=.4 control omits the sea.

- In axial gauge [sample.cpp](sample.cpp) updates each independent angle with a symmetric proposal, including rare broad steps. Every eighth sweep it proposes a signed twist $δ=±2π/(W L_i)$, adding $jδ$ to interior layer j links in direction i and subtracting $Wδ u_i$ from θ. Only x,i faces change modulo $2π$. The code checks face reconstruction and integer defects. Count x,i,j cubes separately from the bulk definition.
- Each start records 384 measurements after 600 sweeps, retaining 128 fields at spacing 12. [wilson.py](wilson.py) weights those fields by the exact positive determinant, with no noisy estimate. It tests dense and Schur solves, gauge covariance, sign and the projected inverse. [score.py](score.py) checks all free charged channels by independent Fourier inversion. Nominal errors use 16 contiguous blocks across the two starts. The log also gives doubled block lengths. Effective size $(\sum w)^2/\sum w^2$ addresses weight concentration only.
- The first hot W2 L4 temporal h was **−21.39**, with residual defects. Combined sea h was −7.75. The .1 hot starts show residual defects even when the cold starts have none. Do not use these for the speed claim. At .4 the defect density is .306–.327 and stiffness near zero. The long rerun uses independent seeds and **10000** warmup sweeps. No detected .1 defects remain. The three sea stiffness components range from 5.48 to 5.91 and each clears five nominal errors. Rare winding moves still preclude a reliable topology error. All weight effective sizes exceed 255 of 256, largest fraction below .0045. The B run has no accepted flux changes, and h=5.14,5.10,5.10. Good weight overlap did not repair the original disequilibrium.

## What the two channels actually say

Average the spin trace of $γ_4 D_W^{-1}$ over time origins with the antiperiodic sign across the seam, signed momentum stars, and reflection about T/2. Take the real part. Use no time-zero fermion contact. For the field, use its periodic real autocorrelation. From each triplet use
$$
 E(t)=\operatorname{arcosh}[(C(t-1)+C(t+1))/(2C(t))],\qquad
 R(t,k)=\sqrt{E_c(t,k)^2-E_c(t,0)^2}/E_g(t,k).
$$
R is a rest-subtracted secant ratio, not a massive group velocity. The formula is exact for one symmetric pair of images. Nonpositive triplets, impossible square roots and failed jackknife replicates give nan. The separate logarithmic ratios in the logs ignore images. At W2 L6, $k_i=π/3$ for each active component, T=12, same configurations and bare masses in both channels.

| square mass, t | field axial / diagonal | left charge rest / axial / diagonal | R axial / diagonal |
|---|---|---|---|
| free, 2 | .9624 / 1.3170 | .7419 / 1.0757 / 1.2895 | .8093 / .8009 |
| .1 long, 2 | .9669 / 1.4087 | .7733 / 1.0976 / 1.3089 | .806 ± .070 / .750 ± .080 |
| .1 long, 3 | .9699 / .6241 | .7711 / 1.0952 / 1.3060 | .802 ± .160 / 1.689 ± 1.295 |
| .10652, 2 | .9424 / 1.3840 | .7780 / 1.1010 / 1.3119 | .827 ± .062 / .763 ± .081 |
| .10652, 3 | .8265 / .8676 | .7750 / 1.0977 / 1.3083 | .941 ± .234 / 1.215 ± .405 |

The right dressing at .10652, t=2 gives .827 and .763. Changing W2→3 at L4 changes the long .1 left rest estimate .7749→.7148 at t=2, .7734→.6720 at t=3. Some field ratios fail even at t=2. In the [free transfer](bounds.log) the lowest true W3 rest energy is .54451 while the t=2 estimator gives .67693. Layer 1 sees multiple bands. The free axial ratio at q=.002 rises from .88795 at W2 to .99702 at W128, but remains .83628 at W128 and q=π/3. The finite gaps show momentum sensitivity. They cannot establish the low-momentum threshold.

## Can a faint lower level hide?

In the .10652 field matrix, use first and half the second sine harmonic. [Moment log](force.log) gives an axial equal-time smaller eigenvalue .001411 ± .000038, then .000004 ± .000020 at t=1. An effective one-state weight .16392 ± .00455 at t=1 compares to .08235 from the Gaussian bare K and .17521 replacing K by h. Neither the rank nor the negative late diagonal means justify extracting a massless residue.

[Z3](guards.py) uses the actual rounded .10652 left and gauge records, separately for each channel, with independent tolerances of three reported errors plus .000002. These boxes are sensitivity tests, not simultaneous confidence intervals. Use a positive sum of symmetric images on a rational grid in $x=e^{-E}$, normalized at the first observed time. In the [solutions](guards.log), both axial channels admit spectra with all x ≤ .41 (field) or .344 (charge), and others with at least .001 of first-observed amplitude at x=.74 or .60 respectively. The latter charge level has E=.511 against a dominant E near 1.10. Ten percent fails for that charge on this grid. Even .001 fails for the diagonal charge there. An unsatisfiable restricted grid does not exclude all spectra. The boxes omit joint matrix constraints. Separately, the [exact synthetic counterexample](spectral/README.md) matches **every** T=12 moment at every momentum with speeds 1 or √(9/8). Neither exercise supplies a second local Wilson theory. Distinguish tested mobility, a fitted excited band and a proven threshold.
