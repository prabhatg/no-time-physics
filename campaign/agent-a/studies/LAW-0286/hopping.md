# A positive transfer with an independent kinetic term

[Forecast](hopping-plan.md) · [Fock calculation](hopping.py) · [Output](hopping.log) · [Occupancy counts](late.log) · [Stress carrier](stress/README.md)

## Isolated cell

Use a finite canonical Fock space of four spinor modes on each of five sites. Give a central site four labeled neighbors and use identity transports in a chosen frame. Define fᵃᵢ=c₀†γₐcᵢ−cᵢ†γₐc₀ and V as the normal-ordered epsilon determinant of the four f columns divided by 120. Hermitian Euclidean Clifford matrices make each f anti-Hermitian. Normal ordering here keeps the quartic creation and quartic annihilation part, removing all contractions. On reversal the four minus signs cancel, and reversing the even bilinears has positive sign in that top part. Thus V is Hermitian. The [explicit four-particle calculation](hopping.log) has 2,376 nonzero entries for 120V with squared Frobenius norm 73,728. The interaction is present.

    H = −h Σᵢ (c₀†cᵢ+cᵢ†c₀) + gV,    h>0, g real.
    T = exp(−δH/2)† exp(−δH/2),    δ>0.

Total particle number is conserved. For any nonzero vector v, v†Tv is the squared norm of an invertible exponential acting on v. This supplies positive transfer with an explicit time step. It replaces the cross-plane dynamics, retains the four-vector volume interaction within one slice and introduces a hopping amplitude. It does not establish positivity of the original Euclidean action at a different coupling. There is no spatial cycle on this isolated tree, hence no flat-flux harmonic.

## A discriminating experiment

In the one-particle sector V vanishes. The one-spin spectrum is −2h,0,2h with multiplicities 1,3,1. The spatial ground state has central amplitude 1/√2 and leaf amplitudes 1/√8. Use P=N₁−N₂ and C=c₁†c₂+c₂†c₁ with spin summed, in the same fixed frame. Subtract the ground-state means 0 and 1/4. The exact connected Euclidean functions at separation τ in supplied units are

    ⟨P(τ)P⟩ = exp(−2hτ)/4,
    ⟨C(τ)C⟩connected = exp(−2hτ)/8 + exp(−4hτ)/16.

Both have positive weights. At equal time in the full normalized identity state both raw second moments are 2. That calibration hides the different spectra in the ground-state experiment. Hold the measured 2h gap fixed and test for the second cross line and its weight 1/16. This transfer has a local gap, distinct polarization weights and no derived gauge constraint. Its single-particle result contains no measurement of g. The independent 24-ray stress construction has not been coupled dynamically to H.

## Counts, area and volume

As a deliberately imposed readout let a spatial edge length be ℓNᵢ with Nᵢ the occupied-mode count on leaf i, ranging from zero to four. Define face area ℓ²N₁N₂ and cell volume ℓ³N₁N₂N₃. They commute at a single reading. ℓ and orthogonal directions are new inputs. The volume record differs from the Hamiltonian determinant V. On the first three leaves the degeneracies follow from the product of three binomial multiplicities. The [enumeration](late.py) gives the following distinct eigenvalues in the indicated units.

* Face area has values 0,1,2,3,4,6,8,9,12,16.
* Cell volume has values 0,1,2,3,4,6,8,9,12,16,18,24,27,32,36,48,64.

The zero-volume subspace has dimension 721 among 4096 three-leaf states. Other unconstrained modes multiply all degeneracies equally. The minimum positive volume is one count cube. No equation forbids zero, enforces a reversal of expansion or selects a monotone clock. The chiral substitution alone has no positive reconstruction here, so it yields no justified physical area spectrum.

For comparison, the [Ashtekar–Lewandowski area operator, equations 4.10 and 4.17](https://arxiv.org/pdf/gr-qc/9602046) includes contributions proportional to √(j(j+1)) for the indicated spin intersections. [Their volume analysis](https://arxiv.org/abs/gr-qc/9711031) uses a different operator construction. [Ashtekar, Pawlowski and Singh](https://arxiv.org/abs/gr-qc/0607039) study a cosmological dynamics with scalar internal time and a bounce. The finite occupation products here have no such spin law or dynamical implication.
