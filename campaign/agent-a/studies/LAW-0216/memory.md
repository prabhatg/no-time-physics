# Can a turn rule defeat the local probe?

[Exploratory extension](stronger-plan.md) · [Geometry checks](check.log) · [Three-hop challenge](probe/README.md)

**Yes for two null steps, with one extra memory register.** Here the instrument remembers the previous edge and multiplies by a turn coefficient. This changes the scalar matrix-power test. The following analytical construction uses the same hidden Lorentz lattice as the variance repair, independent site thinning, and no colors or prescribed segments. The light-cone weights are positive. Take target d δ₊(σ) with d>0. For a massless field d=1/(2π). The additional matter terms are considered separately below.

## Full two-hop distribution

Give each retained primitive null step weight w=d r²/(C₀ h), the [one-hop normalization](signed.md). Permit a turn between two null steps v,w′ only when their **integer** Minkowski product is one. Assign the pair a net weight A(r), implemented by multiplying the two normal weights by A/w². The test requires access to the displacement labels.

Every permitted endpoint has integer squared norm two. Reducing it to the [parent chamber](../LAW-0215/variance/chamber.md) gives (2,1,1,0) up to permutation. Indeed at chamber time t the largest spatial squared norm allowed for a timelike vector is (t−1)²+1 for t≥2 by concentrating the sum t with each coordinate ≤t−1. The squared norm is therefore ≥2t−2. The two ordered decompositions at t=2 are exchanged by a spatial permutation. [Z3 and enumeration](check.py) check the height implication and decompositions. The ordered pair spans a unimodular hyperbolic plane. Its orthogonal complement has orthogonal norm −1 generators (1,1,1,0),(0,0,0,1), so the ordered stabilizer has size eight. Orbit unfolding gives the endpoint measure C₂ r⁻² δ₊(σ−2r²), C₂=2/(8V), in the parent convention. At fixed endpoint the intermediate point is uniform on the two-sphere in its rest frame by rotation invariance.

The continuum product δ₊*δ₊ has interior density π/2 by radial integration in that frame, with exactly this uniform conditional sphere. Two distinct predecessor sites are required by thinning. Thus take

    A(r)=2π d² r³/(C₂ p(r) h(r)²).

After multiplication by p h² C₂/r² this gives (πd²/2)·4r, the correct Jacobian for σ=2r². This matches the **joint** measure including arbitrary bounded intermediate settings on compact windows, with no repeated null ray. The same turn weight fixed from the endpoint density predicts the sphere law. Only the first two orders have been matched.

## Local second moment of the pair signal

For R=T/r≥1 fix a past window of time depth T. Before thinning, permitted ordered pairs number O(R²) by hyperbolic packing of norm-two endpoints and the two decompositions. Two different paths cannot share an endpoint with the other's middle because one displacement is timelike and the other null. Shared endpoints cost O(R²) pairs of paths. A shared middle v of lattice-frame observed depth u allows more possibilities. The partner w′ at depth b≤R has 1−cos θ=1/(ub), so u≥1/(2R). On a dyadic b-shell its directions lie in a cap of angular radius at most C/√(ub). Distinct primitive directions there have separation ≥c/b by integer inner product. Packing bounds the number by C(1+b/u). Summing over b≥1/(2u) gives O(1+log(2R²)+R/u). Averaging its square over middles by the primitive-null intensity 2πC₀ u du gives O(R²(1+log²(2R))). Extreme boosts are included in this average.

The thinned second moment of the number of paths is consequently bounded by a constant times

    h²R² + h³R²(1+log²(2R)) + h⁴R⁴.

For the revised h∼r, p∼r^(5/2) this is bounded near zero. The squared product cost p A²=O(r^(−1/2)) is integrable. The timelike endpoints bound r away from infinity for finite T. The single null row has finite second moment as well, by packing and Bernoulli moments with w=O(r) near zero. Ordinary counts still have the [third-moment obstruction](noise/README.md).

## Why a third detection matters

Every allowed triple satisfies (v+w′)²=(w′+z)²=2. In the continuum those two invariants have an atomless joint law. With identical depth cuts half of the continuum weight has the first larger. [The finite three-hop test](probe/README.md) keeps a nonzero gap under explicit width and angular cuts. No dilution of the global spacing changes the equality. This also illustrates why products involving backreaction or intermediate probes need a separate measurement.

## Adding smooth components as an engineered check

**Exploratory analytical first moments.** The support objection for two strictly timelike hops uses one integer lattice. It can be bypassed by adding an independent Poisson component of intensity λ. Here is an explicit check of its scope. Call the lattice type L with mean intensity ρ and Poisson type P. Let β=ρ/(ρ+λ) be the probability that a typical top is L. Denote the signed smooth density by f and use −d for each null sheet. Read types from receiver back toward the source. Supply σ for evaluating f. No order-only reconstruction is claimed.

| Type word | Weight of a single step or net weight of a two-step path |
|---|---|
| LL | −w/β on primitive nulls |
| PP | f/[(1−β)λ] |
| LLL | A/β on permitted null turns |
| LLP | −w f/(βλ) |
| PLL | −f w/[(1−β)ρ] |
| PPP | f₁ f₂/[(1−β)λ²] |

Here f₁,f₂ denote f evaluated on the respective hops. A two-step total is a separate readout of the register. To realize these words causally, on the first hop carry the edge type and raw factor in an auxiliary channel even when its scalar one-step output vanishes. On the second apply the indicated normalization and gate, discarding all other words. A PL first hop in receiver-first notation can therefore be silent in a one-hop measurement. For LLP insert the independent Poisson source. For PLL integrate the lattice middle by stationarity at intensity ρ and then use its Palm null law. For PPP use Poisson factorial moments. This gives the four terms of K⊗K, with absolute first moments on compact windows. No claim is made here about higher noise moments of the hybrid. The extra channel, geometric evaluation and readout rules are costs. The pure three-null test still excludes any continuation that uses the same null turns and allows only these lattice null links.
