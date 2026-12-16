# Does the projected photon predict the triplet rate?

**No unique four-current coefficient follows from the quadratic data.** At unchanged charges, masses, transverse propagator and zero-field stress response, a local gauge-invariant quartic vertex in the effective action changes the triplet width. We derive its interference coefficient. The electron box in a specified microscopic completion still needs independent calculation. The effective rival is allowed only when the higher vertices have not already been fixed by such a completion.

[Plan](plan.md) · [Lean](Box.lean) · [Exact identities](guard.py) · [Threshold matrices](tensor.py) · [Intervals](precision.log) · [Replay](replay.sh)

## Constructive challenge at fixed spectrum

Work to the leading hard annihilation order at threshold in electron units, signature +−−−, with q=2p, p²=1 and three real photons kᵢ, xᵢ=q·kᵢ/2. Then Σxᵢ=2 and 0<xᵢ≤1. In radiation gauge p·εᵢ=0. For an ordered tree diagram i,j,k let the numerator be

    N = slash(ε_k) [1+slash(k_k−p)] slash(ε_j) [1+slash(p−k_i)] slash(ε_i).

The electron denominators give 4xᵢxₖ. With spinors stripped, its spin-vector numerator is

    B^μ = Tr[(slash(p)−1) N (slash(p)+1) γ^μ]/8.

Indeed, in the rest frame Bⁱ is minus half the trace of the lower-left two-spinor block of N times σⁱ. Sum B/(4xᵢxₖ) over all six orderings for the triplet tree tensor. Common spinor and coupling factors cancel below.

**A new independent vertex.** Treat each projected photon in turn as the virtual leg of momentum q, crossed relative to the other three. Form the local quartic polynomial by the following rules.

1. Contract B with q²ε₀−q(q·ε₀) on the virtual leg. On all real transverse legs this vector would vanish, so the summed vertex selects only the virtual leg in this process. Use p=q/2 in the polynomial.
2. In B replace each other εᵢ by (q·kᵢ εᵢ−q·εᵢ kᵢ)/2. These are contractions of field strengths. Replace the denominator factor 1/(4xᵢxₖ) by xⱼ/4.
3. Sum over all assignments to the four legs. Each polarization now annihilates its own momentum under the Ward substitution. There are no denominators in momenta. Inverse Fourier transformation with the required powers of electron mass gives a local derivative operator. The trace pairs all Lorentz indices after contraction, so only even total momentum powers appear. Take a real coefficient. The term is even under charge conjugation. Covariant metric contraction and symmetrized covariant derivatives preserve quartic field order.

At threshold the three real replacements multiply the numerator by x₁x₂x₃. The remaining xⱼ/4 restores exactly h=(x₁x₂x₃)² times the tree diagram. The virtual q² cancels the leading transverse photon denominator for a conserved spin current. At this one kinematic point any finite nonzero projected residue can also be included in the normalization. Normalize the independent Wilson coefficient c so the new amplitude relative to tree is c(α/π)h. This is a convention for the free strength, with no new angular fit. It can represent a contact term in the four-current generating functional. In a Maxwell description a term proportional to the photon equation of motion can be traded into a current–three-photon contact by a field redefinition. The physical comparison holds that other contact fixed. The term leaves even all-real four-photon scattering unchanged at this order.

The zero-field quadratic response of the effective action is unchanged for every momentum, including after differentiation with respect to the metric. The vertex does change higher correlations. This comparison is between effective vertices at the stated order. Adding an interaction to a bare action and integrating further loops could alter lower vertices and require rematching. No UV completion, all-orders equivalence or independent shift of the electron loop in minimal QED is asserted.

## A test beyond the total rate

Use the threshold [Ore–Powell distribution](https://geant4.web.cern.ch/documentation/dev/prm_html/PhysicsReferenceManual/decay/OrthoPositronium.html). Since 1−cos θⱼₖ=2(1−xᵢ)/(xⱼxₖ), its unpolarized weight in dx₁ dx₂ is proportional to W=Σ(1−xᵢ)²/(xⱼxₖ)². [Exact matrices](tensor.log) confirm the spin and polarization sum 8W in three rational triangles, including arbitrary test gauge shifts, zero singlet trace and all Ward substitutions. These are spot checks. The threshold distribution is an input, without a claim of soft-endpoint precision for the bound state.

For one term put u=1−x₁, y=x₂. Integrating y from u to 1 gives 2u(1−u)/(1+u)²−4u² log u/(1+u)³. The first term integrates to −4+6 log 2. For the second, split u²/(1+u)³ into (1+u)⁻¹−2(1+u)⁻²+(1+u)⁻³. The three log-weighted integrals are −π²/12, −log 2 and −1/4−(log 2)/2 by the alternating square sum and integration by parts. Thus ∫W=π²−9, while ∫Wh=3∫₀¹ x³(1−x)² dx=1/20 exactly. The linear interference gives

    ΔA_o = c/[10(π²−9)],  ΔΓ_o/Γ_tree = (α/π) ΔA_o.

At xᵢ=2/3 the normalized spectral density changes fractionally by (α/π)[2c(2/3)⁶−ΔA_o]. This tests the shape after removing total normalization. A finite energy bin and acceptance would need integration. With [the previous published QED baseline](../../LAW-0209/radiation/README.md) and fixed constants, the conditional results are

| c | ΔA_o | Width change relative to tree | Normalized central change | Rate per μs |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 7.038864 |
| 1 | .114995 | 267.112 ppm | 140.735 ppm | 7.040790 |
| 10 | 1.149948 | 2671.122 ppm | 1407.354 ppm | 7.058125 |

All pass the loose 1% screen against 7.0401 per μs. These shifts exclude coefficient squares and other higher orders. Shape changes could also arise from different higher operators. A unique box coefficient requires more than a two-point measurement.

## Singlet precision

The direct benchmark located is [Al-Ramadhan and Gidley, PRL 72, 1632](https://doi.org/10.1103/PhysRevLett.72.1632), also quoted in [Adkins et al., Eq. 2](https://arxiv.org/pdf/hep-ph/0305251). Gas measurements with magnetic mixing give 7990.9±1.7 per μs, equivalent to about 213 ppm from the rounded numbers. No more precise direct rate was identified in the search. The [previous line calculation](../../LAW-0210/decay/README.md) adds 2.41427262 ppm relative to the tree rate 8032.50267 per μs. That is **.01939265 per μs**, about 1.14% of the quoted uncertainty. Electron polarization alone at first insertion already gives 2.41364031 ppm. The additional rows and cutoff difference at first insertion give only .00008296 ppm. The remaining .00054935 ppm comes from further insertions on that line. The tiny projected contact difference is below the printed precision. These are partial radiative effects already overlapping ordinary QED, so adding them to a full QED prediction would double count.

**Scope.** Box.ward, restored and null prove cleared integer identities. Z3 checks real substitutions, SymPy verifies polynomial integrals and matrices, and Arb propagates inherited numerical inputs. The field construction and phase-space reasoning are analytical. A first matrix check required expansion before structural equality. All tests replay under the parent environment. Duration comes from an externally normalized width, length from supplied momentum and mass scales. A fundamental metric with identical records remains possible.
