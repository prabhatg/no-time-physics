# SU(3) with mobile fundamental matter

**No linear static potential is resolved over the three accessible separations.** At β=2 the positive face model has a screened two-source channel whose one-step energy nearly stops rising between separations two and three. The bare-string correlators are too noisy to identify the large-time spectrum. The neutral density moves. Two ways of gauging the same free matter polynomial give very different short-lag correlators. This experiment determines neither an interacting limiting speed nor a fundamental tension.

[Original plan](protocol.md) · [Longer burn](extended.md) · [Longer axis](reach.md) · [Sampler](sea.py) · [Orbit control](orbit.py) · [Base scores](read.log) · [Extended scores](reach.log)

## Common geometry, different matter actions

Use periodic coarse integer sites with all half-grid links physical. Define U as the SU(3) transporter from a link's head to its tail. Use the fine Wilson action with β=2 multiplying 1−Re tr P/3 per plaquette. One complex fundamental scalar on each coarse vertex has m=.1 and h=.25. The static probes carry fundamental and conjugate representations. This color study replaces U(1) by SU(3) on the same type of lattice. It omits spin, other flavors and electromagnetic coupling. The controls are scalar matter theories. No hadron or QCD scale is fitted.

In d spacetime dimensions the **cell** action adds a fundamental χ at every center of every k-dimensional face, k>0. Its coupling is 6h times 2ᵏ/3ᵈ times the mean of |χ−Uγφ|² over all 2ᵏ corners and k! shortest fine paths from a corner. Use the normalized complex Gaussian integral per auxiliary color component. After center elimination, A maps φ to the mean transported corner field multiplied by √(2ᵏ/3ᵈ). With m²=.01 the coarse inverse is

$$
H_c=.01 I+1.5[(1-3^{-d})I-A^\dagger A].
$$

The **direct** control uses straight products of two fine links as coarse links. An offset z in {−1,0,1}ᵈ with k nonzero entries receives weight (2/3)ᵈ⁻ᵏ(1/6)ᵏ, shared equally among the k! shortest orders of its active coarse axes. Sum these transports, including z=0, to get M and set

$$
H_d=.01 I+1.5(I-M).
$$

Positive Euclidean quadratic forms follow from the mean-square inequality for A and unitary averaging for M. The lower bound in each case is .01 I. Both flat inverses are .01+1.5[1−∏ᵢ((2+cos pᵢ)/3)]. The sampler checks all flat eigenvalues with tripled multiplicity, random local SU(3) covariance of both matrices, Wilson invariance and Hermiticity.

### Physical transfer distinguishes the couplings

For the cell theory cut at an odd fine time. Retain the fine spatial links and the centers there. Every corner-to-center path lies entirely in one closed half, even when it runs along the cut. Each fine Wilson plaquette also belongs to a half. Split on-slice weights symmetrically. Time reflection reverses temporal transport and exchanges halves. Integration over the middle variables gives a Gram operator with quadratic form ∫|B†f|². Haar averaging implements the Gauss projection. With external charges, retain the source color indices on the cut and contract the reflected halves over those indices as well. Unitarity gives the required adjoint. The argument concerns the full spatial boundary algebra. Eliminating unobserved boundary links need not preserve a Markov description in the observed variables.

For the direct theory take spatially uniform scalar L times the first color vector and homogeneous coarse spatial links diag(−1,−1,1) in one direction, identity elsewhere. Compare that sign in x versus y. Coarse links can be realized by fine links. For a time-crossing shortest path the time hop's random rank u gives the average product of (1−u)yᵢ(X)+u yᵢ(Y) integrated from 0 to 1, with y=1/3 on the sign axis and 1 otherwise. This yields 1/3 on the diagonal and 11/27 off it. At every coarse site the product V of the two forward time links has positive Haar probability of Re V₁₁>9/10. A finite product of such caps costs a constant independent of L. On this event the mixed exponent per site exceeds the diagonal upper bound by a positive multiple of L². Fine Wilson factors are bounded above and away from zero on the finite lattice. After removing positive outer factors the two-by-two projected minor is negative for large L. For the 1+1 control, compare the identity axis to the sign axis. The coefficients are 1 and 1/3 with arithmetic mean 2/3 across the cut. Use scalar amplitudes L and √3 L. Then both diagonal upper bounds have coefficient one, while the mixed lower coefficient is (9/10)(2/3)√3>1. Thus the direct measurements in either dimension are Euclidean comparisons only. The finite-minor test is necessary for the physical operator by approximating each boundary point with localized wave packets and projecting onto gauge orbits. The projected kernel is continuous and invariant on the orbits.

## Integration and checks

[LAW-0186](../../LAW-0186/color/README.md) had a severe one-pair truncation dependence. Here the Gaussian integral over **all** scalar modes gives weight 1/det H and contraction G=H⁻¹ on each configuration. No particle-number cutoff or selection of a preferred factorization remains. Compare Cholesky on H with a shifted reference K equal to .01+1.5(1−d₀)+2h, using d₀=3⁻ᵈ or (2/3)ᵈ as appropriate. Form Y=I−(KI−H)/K in even/odd temporal blocks A,B,D, eliminate odd slices by S=A−BD⁻¹B† and reconstruct G from the full block inverse divided by K. The log determinant is n log K+log det D+log det S for n color entries. The largest discrepancy across shifts, inverse elements, determinant logs, volumes and starts is below 1.1×10⁻¹³. These are exact Gaussian identities checked in floating point. They do not reassess the old few-state ansatz on its old geometry.

Draw independent whole-link Haar proposals using two orthonormalized complex Gaussian columns and their conjugate cross product. Sweep directions then checkerboard parities. No two links in an update share a fine plaquette. The Metropolis acceptance uses the change in β Re tr(U B†)/3 for the sum B of adjacent staples. Each update obeys detailed balance under pure Wilson. The ordered sweep preserves this measure. Reweight paired observables separately for each determinant. Report self-normalized means with delete-eight-configuration jackknife errors. Effective sample size refers only to weight spread. Errors are local diagnostics and do not guarantee thermalization, correct for repeated comparisons or constitute simultaneous intervals.

The original 2³×4 coarse run from identity links failed badly after 48 discarded sweeps. The mean plaquette in successive quarters was .923, .830, .573 and .167. The reweighted cell W(1,1) was .840 while the Haar start gave .00039. The original records are retained as failures and excluded from physical scores. Both extended starts discard 768 sweeps, then retain 96 fields three sweeps apart. Both reach plaquettes near .129 and cell weight ESS above 95. The extra 6×2×2×4 run to address review 409 uses the extended schedule too. Its starts give mean plaquettes .12849 and .12849 and ESS above 94. The 8×8 control retains the original schedule with ESS above 78. Results pooled only within each geometry use the same sampled links for both couplings.

## Mobile neutral density

Take ρ=φ†φ/√3. Set rᵢ=tr Gᵢᵢ/√3. On each field the two-point function is rᵢrⱼ+tr(GᵢⱼGⱼᵢ)/3. The second term alone gives the connected Wick contraction C. For the full vacuum-subtracted F, Fourier sum **both** terms over displacements, average over all origins and subtract the spatial volume times ⟨r⟩² at zero momentum. At π average the three axial momenta. The momentum belongs to the entire density operator. The table gives F(p,1)/F(p,0) with one jackknife standard error.

| Geometry | Coupling | p=0 | p=π |
|---|---|---:|---:|
| 2³×4 | Cell | .00032270 ± .00000147 | .00028746 ± .00000102 |
| 2³×4 | Direct | .00734886 ± .00002381 | .00554128 ± .00000843 |
| 6×2×2×4 | Cell | .00032200 ± .00000139 | .00028669 ± .00000072 |
| 6×2×2×4 | Direct | .00734385 ± .00000928 | .00554056 ± .00000451 |

On 2³×4 the cell C at one time step and one spatial step is .000009126 ± .000000040 versus .00015289 ± .00000040 at zero spatial displacement. The 6×2×2×4 full cell second-lag ratios are unresolved at both momenta. These measurements show nonzero motion and sensitivity to path transport at the same free spectrum. They do not distinguish scattering from binding or determine the velocity of an isolated charge.

## Static sources and screening

Let Tₐ run back along the temporal line from a′ to a. Write ℓₐ=tr(Tₐ Gₐ′ₐ)/3. The normalized static-light observable L(t) is Re ⟨ℓₐ⟩ divided by its zero-lag value. For two endpoints a,b separated by R, use the static dressing φₐφᵦ†. Wick contraction of the closed insertion gives

$$
B_{raw}(R,t)=\operatorname{Re}\left\langle
  \ell_a \ell_b^*+
  \operatorname{tr}(T_aG_{a'b'}T_b^\dagger G_{ba})/9
\right\rangle .
$$

Keep the second, annihilation contraction. Divide by B_raw(R,0) to form B(R,t). The bare comparison W(R,t) is the normalized real trace of the rectangular Wilson loop. R and t count coarse steps.

On the long axis we reduce noise in pure Wilson by averaging the temporal links on each loop over independent left orbits. [The subgroup](orbit.py) consists of the six determinant-corrected permutation matrices times diagonal cube roots of unity with unit determinant, giving 54 elements. Haar invariance yields an exact conditional average weighted by the local staple exponent. Temporal links within one leg have distinct times. Opposite legs are at least two fine steps apart. Hence no affected plaquette contains two hits, and the conditional mean of the product uses products of conditional means. The sampler checks invariance under rechoosing orbit representatives. This argument does not factorize the scalar determinant. Estimate the dynamical loop as the pure orbit mean plus the difference between determinant-weighted and unweighted means of the original raw loop. The correction still carries sampling noise.

| 6×2×2×4, cell | W(R,1) | W(R,2) | −log B(R,1) | B(R,1)/L(1)²−1 |
|---|---:|---:|---:|---:|
| R=1 | .000307 ± .000158 | .000087 ± .000178 | 8.33096 ± .00128 | .004069 ± .000594 |
| R=2 | −.000034 ± .000164 | −.000257 ± .000176 | 8.33500 ± .00140 | .000018 ± .000081 |
| R=3 | −.000117 ± .000202 | .000074 ± .000169 | 8.33505 ± .00141 | −.000033 ± .000125 |

The paired energy increments are .004043 ± .000600 and .000050 ± .000141. Their difference is −.003992 ± .000635. A constant positive slope is disfavored for this **one-step screened observable**. The large-R values agree with two separately screened sources. B(R,2) at R=2,3 is (5.698 ± .043)×10⁻⁸ and (5.700 ± .045)×10⁻⁸. At R=1 it is unresolved. W at the longer separations cannot support log ratios. Negative Monte Carlo means within errors are left visible. The direct control gives −log B(R,1) of 5.296, 5.308 and 5.309, but lacks a positive transfer in this dimension.

Even for a positive transfer a finite-temperature ratio can mix differences of ordinary and external-sector energies. The temporal period is four, R=3 reaches the half-period, and a low-overlap string may have excited-state contamination. A bare Wilson slope, a resolved string-breaking crossing and an asymptotic confinement verdict remain open.

### Independent 1+1 check

The fine periodic 16×16 pure Wilson control admits a separate calibration. For normalized one-plaquette density w, expand w=Σ dᵣ aᵣ χᵣ. Tensor powers of fundamental and conjugate characters give aᵣ≥0. Integrating a shared edge uses character orthogonality and multiplies coefficients in this normalization. A disk of area A thus has boundary kernel Σ dᵣ aᵣᴬ χᵣ. A punctured torus outside it has Σ aᵣ^(256−A) conjugate(χᵣ)/dᵣ, since each handle integration divides the character coefficient twice by the dimension. Gluing gives Σ aᵣ²⁵⁶. Dropping the exterior nontrivial representations gives the planar normalized fundamental loop a_Fᴬ. The error in numerator and normalization together is bounded by twice the nontrivial sum Σ aᵣ^(256−A), using disk positivity, unit integral and |χᵣ|≤dᵣ.

Jensen gives unit or larger unnormalized plaquette integral. Thus ∫w²≤e² and Σ′ dᵣ² aᵣ²≤e²−1. Every nontrivial SU(3) dimension is at least three. For A≤24 the error is below 10⁻¹⁶. Weyl integration with two phases, the third determined by unit determinant and squared Vandermonde divided by six gives a_F=.12862778532. Doubling the quadrature from 128 to 256 per axis changes it by less than 10⁻¹³. The pure coarse area slope is −4 log a_F=8.20333. This pure-gauge two-dimensional result has no transverse gluons.

After adding the measured determinant correction to this pure control, W(1,1) is .00117 ± .00104 for cell and .00502 ± .00060 for direct. Cell screened one-step energies at R=1,2,3 are 4.0333 ± .0030, 4.0562 ± .0022 and 4.0564 ± .0022. The static-light product again describes the last two well. This is a finite-distance check with dimension-specific weights.

### Matching the two-flavor neutral operator

The original color protocol uses a single sea scalar to retain the LAW-0186 center comparison. To match the main study's flavor choice, a [follow-up](flavors.py) uses 1/(det H)² on the existing four-dimensional pure-gauge records. This changes both the sea and the observable. For two mass-degenerate but distinguishable fundamental fields the operator φ₁†φ₂/√3 has exactly the Wick correlator C and zero annihilation term by independent flavor rotations. Retain the single-flavor static dressing and both its Wick terms. The positive cell argument extends by multiplying the conditional weights. The direct counterexample extends by setting the second boundary field to zero. [Scores](flavors.log) include starts, ESS and both couplings. Every weight ESS exceeds 92 out of 96.

At period four a single periodic cosh must satisfy

$$
D=\frac{C(2)[C(0)+C(2)]}{2C(1)^2}-1=0.
$$

Indeed C(1)=C(2) cosh E and C(0)+C(2)=2 C(2) cosh² E. For a positive cosh mixture D equals the variance of cosh E divided by the square of its mean, using midpoint weights. This identity retains the backward image and avoids fitting a pole.

| Cell geometry | Momentum | C(1)/C(0) | C(2)/C(0) | D |
|---|---|---:|---:|---:|
| 2³×4 | zero | .00032318 ± .00000085 | (2.141 ± .010)×10⁻⁷ | .02483 ± .00468 |
| 2³×4 | π | .00028770 ± .00000075 | (1.695 ± .009)×10⁻⁷ | .02368 ± .00563 |
| 6×2×2×4 | zero | .00032161 ± .00000041 | (2.088 ± .008)×10⁻⁷ | .00938 ± .00246 |
| 6×2×2×4 | π | .00028628 ± .00000037 | (1.649 ± .007)×10⁻⁷ | .00586 ± .00300 |

The zero-momentum discrepancy from a single cosh persists at both volumes. Thermal transitions, short-time contributions and momentum-shell multiplicity can all matter. On the larger volume the two-flavor cell screened static increments are .004021 ± .000613 and .000040 ± .000142. Neither the one- nor two-flavor loop measurements resolve linear growth. This comparison changes the color matter content only. It does not identify color and electromagnetic states.

## Scope and replay

Elapsed time here counts coarse Euclidean slabs and distance counts spatial edges on a stipulated lattice. Neither coordinate emerges from the measured records. A fundamental metric with the same records remains possible.

Run `COLOR187=/absolute/path/to/raw/color/files bash replay.sh` to verify all eight field-summary hashes, Lean, Z3 and all three analyses. Run `bash replay.sh --full` to regenerate the eight streams from their seeds in a temporary directory. Without records or that flag the script checks only the protocols and algebra. [Lean](Color.lean) and [Z3](checks.py) test finite identities and guards for the cut, split and lag comparisons. The group integrals, spectral reasoning and sampling errors are analytic or numerical arguments.
