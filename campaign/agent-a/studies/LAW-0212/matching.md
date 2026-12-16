# Matching scattering, phases and moving poles

[Plan](plan.md) · [Proofs](Matching.lean) · [Fourth-order stability](hard.md) · [Gauge audit](ward/README.md)

## One microscopic input, two reductions

Use distinguishable opposite charges on a common vector field P with transverse quadratic action ½ P D_P⁻¹ P after gauge fixing, and minimal Dirac terms ψ̄ᵢ(iγ·∂−eᵢγ·P−m)ψᵢ. The [projected spectral line](../LAW-0211/optical.md) is fixed independently. In Euclidean momentum h(k)=k²D_P(k²)=1+∫k²/(k²+s)dν(s), h(∞)=W. Here k denotes spatial transfer magnitude. Use the parent spectral continuation for virtual lines. The [microscopic audit](ward/README.md) retains both time orderings, frequency poles and, for charged scalars, the two-photon contact. Only the mixed charge coefficient e_A²e_B² is matched. Isolated masses and external residues are renormalized inputs. Units are m=ℏ=c=1 in the scattering and pole tests, with metric (+−−−).

In the positive-energy CM singlet, use q=p+k as vectors, E=√(1+p²), r=√(1+q²), t=(r−E)/k, and

    A₀=(1+(1+p·q)/(Er))/2,   F=2−1/(Er)−A₀t²,
    V₀=−4πα D_P(k²) F,        V₄=V₀/(1+4t²).

Use d³q/(2π)³. Only equal free energies are determined by tree matching. The [parent spin derivation](../LAW-0211/spin/README.md) specifies these two continuations. With a common regulator, let M be the gauge-theory mixed on-shell amplitude in the same state normalization. Define the irreducible matching value K₀=M−V₀G₀V₀ where G₀ is the free two-body resolvent. No numerical value for the entire real M is assumed. Subtracting the two matching equations eliminates M, including all common crossed and virtual pieces. This fixes a **difference**, leaving the absolute kernel open.

## The correction

Set H₀=2E and Sᵢⱼ=(V₄−V₀)ᵢⱼ/(eⱼ−eᵢ) outside equal free shells, zero on them, eᵢ=2Eᵢ. S is skew and [S,H₀]=V₄−V₀. Transform H₀+λV₀+λ²K₀ by exp(λS), keeping the calibrated line fixed as λ counts exchanges. The λ² coefficient is

    K₄=K₀+J,    J=[S,V₀+V₄]/2.

On every elastic shell J cancels V₄G₀V₄−V₀G₀V₀. For intermediate k with d=eᵢ−eₖ and eᵢ=eⱼ use x=V₀ᵢₖ, y=V₀ₖⱼ, s=Sᵢₖ and t=Sₖⱼ. The identity is

    (x−ds)(y+dt)/d + [s(2y+dt)−(2x−ds)t]/2 = xy/d.

[Match.mode and shell](Matching.lean) prove it for real elements summed over any finite set. At d=0 use the reduced resolvent omitting the block. Its on-shell absorptive difference also vanishes at fixed smooth regulator because the vertices agree there. This on-shell result does not determine a unique off-shell operator. J above is the particular completion tested in [the hard limit](hard.md). The energy-independent real reduction and the full causal Green function remain distinct.

## Held-out forward energies

Use the [LAW-0211 subtraction](../LAW-0211/tests.md), now at arbitrary p. Subtract the ζ=0 second iteration from ζ=4, then subtract the same difference for a pure Coulomb line at the integrand level. Keep the spherical transfer cutoff until after integrating angles. Put Y=h−1 and c=cos(p,k). The shell singularity cancels algebraically. In electron units

    m²Δ(p)=8α² ∫₀^∞ dk Y(2+Y)/k³ ∫₋₁¹ dc H(t) F²,
    H(t)=t(2+4t²)/(1+4t²)²,   t=(k+2pc)/(E+r).

Both the equal-prescription and pure Coulomb controls are identically zero. A constant in this normalization fitted as −Δ(0) fails at both other momenta. The generated J difference is exactly −Δ(p) with no refit.

| p/m | Certified 10⁷ m²Δ, outward rounded | [Direct numerical](direct.log) | Constant residual sign |
|---|---:|---:|---|
| 0 | 3.8607 to 3.9884 | 3.924058 | fitted |
| .75 | 2.9479 to 3.3815 | 3.160819 | negative |
| 4/3 | 2.4785 to 2.8752 | 2.672928 | negative |

[Interval algorithm](forward.py) and [all grids](forward.log). At p=0 the parent tighter 3.8808 to 3.9677 interval is consistent. For p>0 and k<2p change variable using dc=r dt/p on [−a,b], with a=(2p−k)/(E+√(1+(p−k)²)), b=(2p+k)/(E+√(1+(p+k)²)). Pair the odd factor H over [−a,a]. Set u=(1−k²t²(1−t²)/4)/E. Then F=2−t²−u/r. The paired difference of rF² is 2kt[(2−t²)²−u²/(E²−k²t²)]. The remaining width b−a=k(2−b²−a²)/(2E). Both factors of k cancel before interval evaluation. For k≥2p integrate directly in c. The 500×32 mesh is inconclusive. The two finer meshes separate threshold from either held-out energy.

Endpoint bounds use 0≤A₀≤1, |t|≤1, |F|≤2, |H|≤2. Above K=10⁶ the omitted integral before 8α² is bounded by 8W²/K². For k<.001 the inner integral divided by k has magnitude below 100. In the paired expression use p≥.75, r≤2, |u|≤1, E²−k²t²>.99, widths a≤1 and (b−a)/k≤1. At p=0 use t/k≤1/2. Use Y≤Lk² with L<.000155 from the inherited inverse moment. The final mesh uses .00001 as lower endpoint. The [alternative quadrature](direct.py) uses the original angles and direct ratio, sharing the spectral evaluator. A forward subtraction is a diagnostic of the matching prescription. It is not an inclusive cross section.

## The long-range obstruction

This distinction matters even for exact unitaries. Compare [Ekstein](https://doi.org/10.1103/PhysRev.117.1590), [Polyzou, section IV](https://homepage.physics.uiowa.edu/~wpolyzou/papers/3bf_paper_3.pdf) and [Morchio and Strocchi on Coulomb asymptotics](https://arxiv.org/abs/1410.5612). Our diagnostic is equality of the two free limits. We assume no existence of ordinary free wave operators for a Coulomb force.

    S(p,q)=8πα h(k) F t / [k³(1+4t²)].

On smooth compact packets away from p=0 put v=p/E as a speed. The leading singular term uses h=1, t=v c and F=1+v²−t². In the free conjugate exp(iTH₀) S exp(−iTH₀), change variable from c to t **before** taking |T| large. This retains the exact phase exp(−2iTkt). Replacing endpoints by ±v, r/p by 1/v and the smooth packet by its value at p costs O(k) in angular L¹ on compact annuli. The resulting dk remainder is integrable. Its oscillations vanish by the Riemann–Lebesgue lemma, as do contributions off the diagonal. The leading odd part has radial integral of −i sin(2Tkt)/k tending to −iπ sign(Tt)/2 with uniformly bounded primitives. Thus the limit is multiplication by −i sign(T) times

    Φ(v)=α∫₋₁¹ |vc|(1+v²−v²c²)/(1+4v²c²) dc
        =α[(5/4+v²) log(1+4v²)−v²]/(4v).

Local uniform domination and square-integrable tails for annular inputs give strong convergence there. The [uniform bound](hard.md) extends this by density and permits exponentiation. The exact two limits are exp(∓iΦ), different at both nonzero test speeds. [Values](verify.log) are .00327200 and .00401320 rad for v=.6,.8. A commuting additive correction cannot cancel both generator limits. At fixed nonzero lower transfer cutoff the limits are zero for the generator. The order of limits matters. The purely Coulomb-subtracted generator has zero limit. This phase is not by itself a rate shift.

An independent reviewer obtained the same coefficient by integrating transverse y=2pq(1−cos angle(p,q)) first. At x=q−p in radial magnitudes, the singular part is (α/π)v PV(1/x) times ∫₁^∞(1+v²−v²/z) dz/[z(z+4v²)], using z=1+y/x². The coefficient agrees with Φ/π. The projected massive contribution is locally integrable.

**Exploratory repair.** Replace S by fS with f=(h−1)/(W−1). This introduces an extra shape choice using the existing measure. Now f=O(k²) at zero and f→1 at infinity. The exponential has identity free limits. The new tree is V₀+f(V₄−V₀). In tower units 1−f≤33/(k²+33) by the spectral support, so the absolute row integral of its difference from V₄ is at most 2αW√33. The bare stability class survives. So does the fourth-order obstruction. Changing the observable requires new dynamics, beyond changing basis and retaining the terms it generates. Compare the field-redefinition examples of [Fearing and Scherer](https://arxiv.org/abs/nucl-th/9909076).

## Moving poles in a finite equation

[Plan](refine.md) · [Code](poles.py) · [All eigenvalues and controls](poles.log). Radial log midpoints from 10⁻⁵ to 8, N=64,128,256, singlet s wave. Use k²+μ² throughout the transfer denominators and in the line with μ=.001,.0001,.00001. Integrate log(k²+μ²) by 40 Gauss nodes. The normalized interaction weight before angular integration is −α Δlog(p) (pq)^(3/2)/π times D_P F. Use 2048-point log interpolation of Y. Doubling both quadratures and spectral samples agrees at displayed precision for N=256, μ=.0001.

At that setting, bindings in 10⁻⁶ m are 12.631564 original, 12.630179 tapered, 12.631564 with J, 12.631564 exact. The last equality is required by similarity. Assign H(P)=√(M²+P²) to the positive mass matrix. [Match.pole and boost](Matching.lean) give the similarity implication and stable gap formula. All three transfers pass 1% at P/m=0,1,2,3. Boosting the free pair alone and adding the unchanged V₀ overbinds by **25.82%, 103.76%, 234.69%** for the moving cases. Covariance was supplied. The N=128 to 256 binding shift at μ=.0001 exceeds 1%, and at μ=.00001 it exceeds 7%. Absolute binding is unresolved at that precision.

A prepared Gaussian of width α/2 has pole residue .8763217. Leaving its vector fixed while rotating the mass changes the residue by −5.12 ppm. A uniform weak lapse multiplying the rest Hamiltonian, after subtracting the two rest masses, probes the signed negative binding contribution. Failing to rotate that operator shifts the binding slope by −.41 ppm. Rotating both gives the original values. This supplies a zero-wave stress control only. No finite-wave stress tensor, dynamical metric or microscopic moving pole is inferred.
