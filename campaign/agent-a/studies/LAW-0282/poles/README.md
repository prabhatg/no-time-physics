# What the Weyl coefficient leaves undetermined

[Forecast](design.md) · [Lean](Pole.lean) · [Lean output](lean.log) · [Enclosures and Z3](poles.py) · [Results](poles.log)

**The matched masses cancel the vacuum determinant and leave positive inverse Newton coupling. They also leave a whole family of unstable spin-two exchanges.** For this particular one-loop continuum kernel every finite local Weyl-squared subtraction leaves a spacelike pole, a first-sheet complex pair, a double pole or a timelike ghost. This result requires extrapolating the resummation through the matter scale. It says nothing decisive against a low-energy effective theory with a cutoff below the poles.

## Conventions and candidates

Use Euclidean z=q²/M², δg=2h, h transverse traceless (TT). Suppress tr h². At quadratic order −R/(16πG) gives q²/(16πG) and the Weyl invariant C² gives 2q⁴. Invert the full quadratic TT kernel between conserved TT sources. A timelike negative residue relative to the massless pole is a ghost in this exchange. A positive z pole is spacelike. Complex first-sheet poles violate an ordinary positive spectral representation. Their existence alone does not select a Lorentzian contour or demonstrate a unitary Lee–Wick prescription. See [Tomboulis on large N](https://doi.org/10.1016/0370-2693%2877%2990678-5) for context.

* **Direct spectral trace.** Set M=Λ. [LAW-0281](../../LAW-0281/spectral.md) gives 4κΛ⁴ H(z)/(16π²) per Dirac slot with H=(1+z/4)F−1 and F=∫₀¹exp[−zu(1−u)]du. Since H=z/12−z²/40+…, the local action coefficient of C² is −κ/(320π²). Multiply by exp(−m²/Λ²) for a massive slot. A signed heat profile weights this coefficient by its total mass-damped weight. This is a tree action with no logarithmic running of its own. For an additional dynamical Dirac determinant the UV anomaly weight is 6/120 per Dirac field.
* **Matched determinants.** The free-matter UV coefficient is cₐ=(N_real scalar+6N_Dirac+12N_vector)/120 in units multiplying C log(q²/μ²) C/(32π²) here. Each matched block contributes 10/120. All three give 1/4. The scalar improvement changes the scalar-curvature sector and Newton term while leaving this spin-two coefficient unchanged. See [Duff](https://arxiv.org/abs/2003.02688), [massive form factors](https://arxiv.org/abs/1812.00460) and the derivation below.
* **Composite metric.** Unknown Weyl coefficient and unknown UV poles. A local Grassmann variable carries no established continuum particle multiplicity. In an exponentially clustered regime the connected metric correlator has no massless pole. A vanishing channel cannot be inverted to extract a four-derivative term. In a putative continuum phase one must measure the connected propagator, remove contacts, establish its massless residue, then fit the inverse including the running and local pieces. Postulating one light free Dirac species would add 6/120 conditionally. It supplies neither a local subtraction nor a generated frame.

## Massive TT kernel, without a UV approximation

Use the [three blocks](../../LAW-0281/vacuum/README.md) with m²/M²=n=1,2,4 and scalar couplings ξ=1/6,3/8,5/24. Fix 1/G=M² ln2/(6π). At proper time u let x=uq². The Ricci-squared form factor of a scalar is Bₛ=(x/6+F−1)/x² from [Codello and Zanusso](https://arxiv.org/pdf/1203.2034). The spinor heat trace gives x²Bᴅ=2x/3+4(F−1)+x(F−1). With the determinant signs the difference Bᴅ−4Bₛ=(F−1)/x survives in the proper-time integral with prefactor q⁴/(32π²). Linear curvature has already furnished the fixed Einstein term. Use

    (F−1)/x = −∫₀^{1/4} √(1−4v) exp(−xv) dv.

This follows by integrating the exponential up to u₁(1−u₁) for each parameter u₁∈[0,1]. Subtract its x=0 value −1/6 before integrating with exp(−um²)du/u. The logarithm of the ratio gives

    J(s) = ∫₀^{1/4} √(1−4v) log(1+sv) dv
         = [−1/3−a+a²B]/3,   a=1+4/s,   B=atanh(1/√a)/√a.

The last form follows by substituting t=√(1−4v) and integrating by parts. For −4<s<0 use B=−atan(1/√(−a))/√(−a). Continue from positive z on the plane slit along (−∞,−4]. Normalize by M²/(16πG). The inverse exchange becomes

    K(z)=z²D(z),    D(z)=1/z+c+(3/ln2) Σₙ J(z/n).

The finite local C² term is c/(32πGM²). There is a logarithmic divergence to subtract even when the vacuum and Einstein divergences cancel. Varying this renormalized parameter changes the theory at fixed G. The zero-momentum choice c=0 is a benchmark. This Dyson resummation keeps free massive matter bubbles and omits graviton loops and further higher-derivative terms. Replicating all blocks N times and scaling 1/G and the local coefficient by N gives the same normalized kernel at leading large N. Accuracy near the poles for a single copy is uncontrolled.

## Certified witnesses

Entries give nonzero zeros of K, with momentum scale √|z| in units of M. For the direct trace use K=12H and the repaired K=12H+z. In the latter the massless residue is 1/2, elsewhere 1. Residues are for 1/K and the member in the upper half-plane.

| Kernel | z | Scale | Residue |
|---|---|---:|---|
| Trace | 6.768124 | 2.602 | −2.5934 |
| Trace | 6.677177 ± 32.989753 i | 5.802 | −.6797 + .1606 i |
| Repaired trace | 2.687480 ± 12.959847 i | 3.638 | .0339 − .4389 i |
| Massive, c=0 | −.208335 ± 2.831059 i | 1.685 | −.5080 − .0350 i |
| Massive, c=1 | −1.192573 | 1.092 | −1.2618 |
| Massive, c=−1 | 1.160465 | 1.077 | −1.1790 |
| Massive, c=−1 | 10.168221 | 3.189 | .1702 |

These are witnesses for the entire heat kernels, with no completeness claim. Neither heat kernel has a negative real zero since for 0<t<4, F(−t)≤exp(t/4)<1/(1−t/4), and above that the prefactor is nonpositive. The local positive repair removes the spacelike zero but leaves complex poles. Higher-order matter corrections to either heat kernel require additional input.

**UV control.** J(s)=(ln s)/6−4/9+o(1). Replacing the sum in D by (ln z)/2−(ln 8)/6−4/3 gives two spacelike zeros at c=0, z=.078214 and 28.317943. Neither is a zero of the full massive expression. In particular the lower scale lies outside the approximation. A positive anomaly coefficient alone does not locate a pole.

## Complete first-sheet classification for the matched blocks

This extension beyond the three forecasts uses an analytic argument with interval-enclosed transition values. Put k=3/ln2. Interchanging the v integral with the once-subtracted dispersion integral for log gives

    D(z)=1/z+c+∫₄^∞ρ(t)[1/t−1/(t+z)]dt,
    ρ(t)=(k/6) Σₙ max(0,1−4n/t)^(3/2).

For real x>−4 away from zero, x²D′=−1+∫ρ[x/(t+x)]²dt strictly increases moving outwards from 0 on either side. It becomes positive at both extremes, by the certified brackets in the log. Hence D has one maximum on (−4,0) and one minimum on (0,∞). Solve D′=0 then shift c to set D=0. The two transitions are c₋≈−.662602535186 at x=3.228754 and c₊≈.771980823505 at x=−2.372928. The threshold D(−4+)=0 occurs at cₑ≈.980143934712 using J(−4)=−1/9.

For completeness count zeros of D by the argument principle. On a large circle the real logarithm dominates uniformly and the argument change tends to zero. From −∞ to −4 the upper lip has imaginary part πρ>0. Its argument goes from 0 to π if c<cₑ and to 0 if c>cₑ. The returning lower lip gives the same change. The small circle at the branch point contributes zero in the limit for c≠cₑ. D itself has one simple pole at the origin. Thus there are two zeros counting multiplicity below cₑ and one above. At equality D has a simple leading term proportional to z+4 there, with positive derivative and remainder O(|z+4|^(3/2)) from J. The clockwise indentation contributes −2π while the two lips give 2π. One interior zero remains.

| Finite subtraction | Extra first-sheet poles |
|---|---|
| c<c₋ | Two spacelike |
| c=c₋ | Double spacelike |
| c₋<c<c₊ | One conjugate pair |
| c=c₊ | Double timelike |
| c₊<c<cₑ | Two timelike, nearer zero with negative residue |
| c≥cₑ | One timelike ghost, also a branch-point singularity of the exchange at equality |

A cross-check uses Cauchy–Schwarz. For a nonreal root w taking the imaginary part gives ∫ρ|w/(t+w)|²=1. Two distinct upper roots z,w would give ∫ρ[z/(t+z)][w/(t+w)]=1 by subtraction. Strict Cauchy–Schwarz forbids this since the rational functions cannot be conjugate multiples on a continuum. A real root with D′≤0 likewise has squared norm ≤1 and excludes an upper root.

The ghost scale at c=1 would correspond formally to a static range 1/(1.09205 M) in natural units. A torsion prediction needs M, the subtraction, source couplings, the scalar sector and a consistent prescription for the bad pole. The calculation supplies no measured range or physical particle.

## Reproduction and scope

Run `bash replay.sh` from the parent environment, optionally with `--skip-lean`. Lean proves four algebraic steps. Z3 checks five exclusions and one witness. At 256 bits acb encloses each simple zero in a disc of radius 10⁻¹² about its logged center b by checking |K(b)|/r + sup|K′−K′(b)| < |K′(b)| on a containing square. Rouché then gives exactly one zero in that disc. Real centers imply real zeros by conjugation. For F the term ratio is −z/(4n+2) and the tail past 180 is bounded by twice the last magnitude on these boxes. The ODE 2zF′=1−(1+z/2)F supplies the derivative. Arb bisection encloses the two stationary points. Continuum inputs, contour reasoning and the interpretation of residues are analytical, outside the formal proofs.
