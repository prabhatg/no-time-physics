# LAW-0074 · Exact spring response versus strict event locality

[Registration #222](https://github.com/prabhatg/no-time-physics/issues/222) · [Protocol freeze](https://github.com/prabhatg/no-time-physics/commit/3b3f9619afd98100a49e9155ee93aeb5a7b6f79e) · [Frozen forecasts and register](https://github.com/prabhatg/no-time-physics/commit/551abf0d064a3932122862c13a7beda98832625a) · [LAW-0073 predecessor](../LAW-0073/README.md)

**The requested exact combination failed at the stipulated reporting pitch.** The constructive candidate is strictly nearest-neighbor per substep, canonical, and exactly conservative for a positive step-dependent shadow energy. It retains the original static compliance. Its original-Hamiltonian energy, finite-pitch dispersion and dynamic boundary response fail the exact-match test. The registered obstruction test passed.

| Frozen check | Result |
| --- | ---: |
| Original static end compliance and balanced rest state | 64/64 fixture-refinement combinations |
| Canonical form, positive shadow energy, angular momentum and one-link support | 64/64 |
| Zero first-report far momentum for the local update | 64/64 |
| Certified nonzero first-report far momentum for exact flow and midpoint | 16/16 fixtures for each |
| Original physical energy changes at first local substep | 64/64 |
| Modal half-trace differs from both references at all tested refinements | 20/20 modes |
| Eight substeps beat one by more than 32× | 16/16 boundary cases, 20/20 bulk modes |

![Boundary and modal errors decrease under local refinement](refinement.svg)

## Constructive local update

Write the chain energy as H=(pᵀM⁻¹p+qᵀKq)/2. A half drift, full elastic kick and half drift at microscopic pitch δ are

```text
q_mid = q + (δ/2) M⁻¹ p
p_new = p − δ K q_mid
q_new = q_mid + (δ/2) M⁻¹ p_new
```

The drifts are pointwise and the kick reads adjacent sites. Both are canonical shears. The internal torques cancel in the momentum sum. The exact energy of the update is

```text
Hδ = [qᵀKq + pᵀ(M⁻¹ − δ² M⁻¹ K M⁻¹/4)p]/2.
```

Its metric is positive off the uniform displacement mode if δ² λ_max<4, where λ_max is the largest squared frequency. A certified row-norm bound established this on all trial refinements. The elastic term is unchanged, so balanced static end torques give the same series compliance. In each mass-normalized eigenmode, the map preserves diag(λ,1−δ²λ/4). It shares the original mode shapes and changes the per-event phases. Its local half-trace is 1−δ²λ/2. At h with r substeps the half-trace is T_r(1−(h/r)²λ/2), where T_r is the Chebyshev polynomial. The physical and midpoint references are cos(h√λ) and (1−h²λ/4)/(1+h²λ/4).

Refinement from one to eight substeps improved the certified boundary errors by 63.60× to 81.73×, and modal half-trace errors by 64.53× to 101.15×. The largest boundary error fell from about 0.11349 to 0.001463 in stipulated model units, and the largest dimensionless half-trace error fell from 0.33944 to 0.003356. The reporting pitch stayed fixed at h=1/2. The finite reach grew with the number of substeps.

## Boundary obstruction

The fixtures have 11 to 18 sites. A local unit end impulse reaches at most one link per microscopic step. None of the candidates with one to eight substeps can reach the far end in the first reporting block. Their far-end momentum at that block is exactly zero by the update stencil.

The physical reference momentum follows the cosine series in K M⁻¹. For graph distance d the first nonzero far-end term is order t^(2d), with coefficient from the unique shortest path. Rational Taylor sums with a matrix-norm remainder and outward rounding isolate nonzero transfer at the actual reporting pitch in all sixteen cases. Magnitudes range from approximately 6.29 × 10⁻⁵⁰ to 4.75 × 10⁻²⁵. The corresponding midpoint values range from 1.99 × 10⁻²³ to 6.40 × 10⁻¹³. The implicit midpoint reaches the far end through its tridiagonal inverse. These small tails make an exact support distinction between the stipulated references and an operationally local event.

Any bound on one-block propagation, with local initialization and local readout, gives the same consequence beyond that bound, regardless of the number of auxiliary channels. A chain-wide preparation, a global inverse, or a block depth growing with chain length changes the premise. This is a statement about exact boundary transfer, separate from its agreement at finite instrument precision.

## Spectral obstruction

For a homogeneous single-state chain and a reflection-symmetric stencil, the Fourier entries are ordinary polynomials in X=z+z⁻¹. Preservation of physical H and the canonical form J makes S commute with A=JH. For a nonzero oscillator mode the commutant has form aI+bA. The canonical determinant condition is a²+λb²=1, with λ proportional to 2−X. The first potential highest term has even degree and the second has odd degree. They cannot cancel if b is nonzero. Thus within this reflection-symmetric same-state class, finite range, exact physical energy and canonicality leave S=±I.

The spectral result also covers fixed finite auxiliary channels per site. A translation-invariant finite-range symbol has Laurent-polynomial matrix entries. All roots of its monic characteristic polynomial have magnitude bounded by a matrix row-sum norm, which grows at most polynomially along positive real z and stays bounded at finite nonzero z. If an eigenvalue branch matches the target on an open arc of real wave numbers, its characteristic equation remains satisfied by analytic continuation.

With ν=h√(κ/m), the exact-flow branch continues to exp[ν(√z−1/√z)] for z>1, exceeding any polynomial growth bound. The midpoint branch continues to (1+a)/(1−a) with a=ν(√z−1/√z)/2, and diverges at a finite positive z. Either violates the finite-range symbol bound. The theorem concerns exact branch reproduction on an interval at the common pitch. A finite mode fit, approximate dispersion, a nonlocal observable, or a different timing convention is a different target. Background on finite-range Fourier symbols and lattice tails appears in [Exponential tail estimates for quantum lattice dynamics](https://www-fourier.univ-grenoble-alpes.fr/~joye/extail.pdf).

## Verification and scope

Lean 4.19.0 checked degree parity, the finite-reach step, static torque balance and the exact three-rotor midpoint tail. Z3 4.13.3.0 checked the canonical determinant, shadow-energy identity, physical-energy mismatch, oscillator form forced by physical energy and canonicality, the implied determinant equation, and midpoint pole unboundedness. The general spectral conclusion uses the analytic degree and continuation arguments above. The finite holdout is an exact rational computation with certified enclosures rather than an empirical measurement.

The canonical representation and reporting pitch are supplied. The model-level question left open is a local field law with a conserved total energy and specified accuracy on measured boundary and spectral scales. For gauge fields the same construction would also have to preserve local constraints. The benchmark establishes an obstruction to the exact stipulated spring targets while quantifying a feasible local approximation.

Verify the ZIP checksum, extract, and run `bash LAW-0074/verify.sh` with Python 3.12.16, Matplotlib 3.10.8, Lean 4.19.0, and Z3 via system libz3. Set `LEAN` to the Lean executable if needed. The source-only package regenerates the complete inputs, predictions, target enclosures and score and verifies all committed hashes. [Replay package](../../archives/LAW-0074-replay.zip) · [Checksum](../../archives/LAW-0074-replay.sha256)
