# Can local momentum exchange and a Gauss constraint remove the seven corners?

**Certified under an analytical finite-volume reduction.** The old occupation obstruction vanishes. A different obstruction survives a nontrivial SU(3) flux and projection onto physical states. For Δ=2²⁶ every unwanted corner admits an even probe of at most six colored visible modes with connected spectral weight greater than 1/400 within .01 of the physical ground energy. The first excited level may instead be degenerate with the ground. The estimate leaves the intermediate Δ=16 case open.

[Forecast](plan.md) · [Lean](Flux.lean) · [Z3 and exact bounds](bounds.py) · [Flux algebra](exact.py) · [Full zone](zone.log) · [Physical pair extension](continuation.md) · [Center-flux string proxy on the actual Poisson orders](tension.md)

## One local action

Supply continuous Hamiltonian time, periodic three-space of side L=4, lattice pitch and a static gauge orbit. In units aH take

    H = (c† d†) h (c d)ᵀ + Δ Σₓ J(dₓ)
    h = τ₃ K + τ₁ W
    K = Σᵢ σᵢ (Tᵢ−Tᵢ†)/(2i),    W = Σᵢ (2−Tᵢ−Tᵢ†)/2.

The Pauli matrices τ distinguish the visible c and mirror d components. Each carries two spin entries and one family of 16 labels. T is a unitary color-covariant forward hop. This is a nearest-neighbor Wilson model with ordinary local components. The prior exact momentum projector is dropped. On all 32 d modes per site take the same J=2(P_even−|S⟩⟨S|)+P_odd, S=(empty+full)/√2. J preserves parity and SU(32), including the Spin(10) spinor action on the 16. Only the color subgroup is gauged. The interaction has a unique isolated ground state and isolated addition/removal gap Δ.

The full/empty term changes global occupation by 32. Its Fourier transform contains a vacuum-to-32 amplitude of modulus Δ V⁻¹⁵ on any allocation of one momentum per label summing to zero modulo the reciprocal lattice, V=L³. Give 30 labels momentum zero and the other two opposite one-step momenta. Translation is exact while occupation at momentum zero changes by 30. Thus the LAW-0204 proof using an independent residue modulo 32 at every momentum does not transfer. The vertex is a color singlet when completed over all allocations. The all-zero and nonzero total momentum controls are in [the algebra check](exact.log).

Propagation is local in the supplied frame. Each nearest-neighbor bond in the chosen color frame has norm ≤64 by summing 64 sine and 64 Wilson swaps of norm 1/2. In the onsite interaction picture this bound and the bond supports are unchanged. Iterating the commutator estimate between even local observables A,B at graph distance D bounds the norm by

    2 ‖A‖ ‖B‖ |supp A| Σ_{n≥D} (12·64·2 |t|)ⁿ/n!
      ≤ 2 ‖A‖ ‖B‖ |supp A| exp(1536 e |t|−D).

Indeed remove evolution internal to the current support by unitary conjugation, integrate its touching bond commutators and iterate on each new bond. At most six initial choices per site and twelve subsequent choices touch the previous bond. This analytical bound is very loose. It concerns local matter propagation. The spectral probes and gauge frame below need nonlocal access. No physical limiting speed is predicted.

## Flux and the physical Hilbert space

For a color triplet choose constant link matrices C=diag(1,ω,ω²), S eⱼ=eⱼ₊₁ modulo three and I in x,y,z respectively, with ω=exp(2πi/3). Conjugate the matrices on the antitriplets and use identity on singlets. The xy plaquette is ωI. The holonomies C⁴ and S⁴ have only a scalar joint commutant, checked by solving the linear equations exactly. Gauge transformations fixing these links are determined by their value at one site by parallel transport. That value must commute with both holonomies. The stabilizer is therefore the constant center Z₃.

**Gauge constraint used here.** Allow link configurations on just this orbit. A physical wavefunction is an equivariant function of the links with values in matter Fock space. Evaluating it on the chosen representative identifies it isometrically, with normalized orbit measure, with the stabilizer-invariant Fock subspace. Conversely any such vector extends uniquely by gauge transport. The same construction applies to operators that commute with the stabilizer. This is an exact constraint on a frozen orbit. It does not quantize electric fields or sum over inequivalent connections. A lone triplet field is forbidden. An even center-neutral Fourier probe can be extended, at the cost of a gauge frame obtained from the links.

## Free and strong spectra

**Free control.** For X=e^{ipₓ}C and Y=e^{ipᵧ}S the commutator has norm √3 on every unit vector. Expanding [X−1,Y−1] bounds √3 by 2(a+b) with a=‖(X−1)v‖ and b=‖(Y−1)v‖. Thus ⟨W⟩≥(a²+b²)/2≥3/16. Since {τ₁,h}=2W every free colored level has |E|≥3/16. The ± levels pair under τ₂. The filled negative colored bands of two triplets and two conjugates have zero center charge. Uncolored zero modes remain possible. A colored-only connected probe cannot move just these spectators. This bound does not establish that the desired chiral family survives the background.

**K branches.** Write A=(X−X†)/(2i), B=(Y−Y†)/(2i). The singular squares t of A+iB obey

    t³−3t²+3t/2−[sin²(3pₓ)+sin²(3pᵧ)]/16=0.
    λ = ±√(t+sin² p_z).

[Exact Laurent identities](exact.py) check both color orientations. Thus K has two zero directions per triplet at each corner. They also occur at every multiple of π/3 in x,y with p_z a multiple of π on the continuous symbol. Extra roots away from corners need not lie on the finite mesh. A larger box divisible by three changes the holonomy stabilizer. The physical argument below uses L=4.

[The 64 rows](zone.log) give p in units π/2, then three nonnegative λ and six positive free h energies for one triplet, each as a pair of ticks of 10⁻⁸. The conjugate sector follows by p→−p and spin time reversal. [Verifier](zone.py) uses polynomial root isolation, the characteristic polynomial of (W+iK)†(W+iK) and checks on the actual K matrices. Every positive λ in the box exceeds 1/6. The table covers the full free zone and kinetic symbol. The interacting statements below are support bounds, not a diagonalization of the entire interacting spectrum.

### A dressed field with a small commutator residual

Let f be a normalized K eigenvector with eigenvalue λ. Write c(f)=f†c, u=Wf and A(u)=[ΣJ,d(u)]. The local identity [ΣJ,A(u)]=d(u) holds because J eigenvalues on even and odd states differ by ±1. At each site ‖A(uₓ)‖≤‖uₓ‖ by the same parity block signs acting unitarily on the even side. For C(f)=c(f)+A(u)/Δ,

    [H,C]+λC = ([H₀,A(u)]+λ A(u))/Δ,    H₀=H|_{Δ=0}.

Disjoint odd terms anticommute with one another's adjoints. Estimating the norm squared by the anticommutator gives ‖A(u)‖≤√2 ‖u‖. A local commutator with H₀ has radius one and norm ≤576 ‖uₓ‖ by incident swap sums 2·32·(3+3+3) for onsite, Wilson and kinetic terms. Two stars overlap for at most 25 relative displacements. For each displacement Cauchy–Schwarz bounds the sum of products of translated coefficient norms by ‖u‖². Thus the residual is bounded by

    r₀ = 6 (√50·576 + 3√2)/Δ,     ‖C−c‖ ≤ y₀ = 6√2/Δ,

using ‖W‖≤6 and |λ|≤3. At Δ=2²⁶ even after multiplying either error by (1+y₀)⁵ they are below r=1/2500 and y=10⁻⁶. By the product rule and telescoping, monomials of k≤6 such fields or adjoints have residual below kr at their summed frequency and differ from their bare probes by less than ky. The numbers fail at Δ=16. No exclusion at that strength follows.

### A probe allowed by Gauss projection

At one corner choose the four zero annihilators of the two triplet labels and two hole annihilators from conjugate labels. All six have the same center transformation. Denote their occupations by nᵢ. For any physical ground vector Ω there is a center-neutral even monomial O with ‖(1−|Ω⟩⟨Ω|)OΩ‖≥.3.

* If one mean occupation lies in [.1,.9], take that number operator. Its variance is at least .09.
* Otherwise, when one mode is nearly occupied and another nearly empty, move a particle from the first to the second. The input pattern has probability ≥.8 and the output pattern ≤.1.
* For uniformly low or uniformly high occupations, create or remove all six. By the union bound the input probability is ≥.4 and output probability ≤.1. The center and parity are preserved.

For the two transitions the variance is at least the input probability times one minus the output probability by Cauchy–Schwarz. The dressed operator remains center neutral. Projecting its residual on energies at least .01 above the ground bounds its outside norm by 100·6r. The bare connected norm **inside** the window is therefore at least .3−6y−600r>.05. Squaring yields >1/400. This holds independently for each of the seven unwanted corners. It does not establish seven orthogonal low states, single-particle poles or confinement. A degenerate physical ground is also a failure of the unique-gap gate.

### A pair line away from zero

**Exploratory [second freeze](continuation.md).** First compare all three center sectors. In an absolute ground state of definite center charge, three independent triplet zero modes at the origin have a pattern of probability ≥1/8. Map that pattern by a matrix unit to one producing the desired center charge. Such an operator is a monomial of at most six factors since an unchanged bit costs at most two. Its dressed trial vector has norm ≥1/√8−6y and residual ≤6r. Hence the physical ground energy is within .007 of the absolute minimum. Parity is unrestricted in this comparison.

For physical Ω and λ>1/6 the dressed positive annihilator and negative hole annihilator would lower its energy by λ up to error r. The absolute lower bound then limits each *bare* unwanted norm to y+r/(λ−.007)<1/300. The center-neutral particle-hole operator c₊† c₋ at that p has squared norm on Ω at least 1−2/300². It raises energy by 2λ up to the two-factor residual. Its norm in the .01 window around 2λ exceeds √(1−2/300²)−2y−200r>.9. Thus every positive branch on the mesh gives **more than .81 weight** there. This is a prediction for exact ground-state spectral measures under the stated model, including the new off-corner tests. No experimental intensity has been measured.

## Audit and retained gates

[Lean](Flux.lean) verifies charge arithmetic, vertex momentum, union and residual implications and the mixed-area identities. [Z3 and rational checks](bounds.log) certify the real inequalities, including the failed intermediate cap. The representation, Hilbert-space, locality and spectral arguments are analytical. [Exact controls](exact.py) retain the Spin(10) Cartan traces, absence of opposite weights, one, three and four families and both charge assignments separately. Both mixed traces remain −72. Color exchange −4/3,+1/6, earlier 66/68 spin thresholds, slab and projected corner failures stand. No dynamical weak sector, running color coupling or nuclear prediction follows.

A stronger falsifier would test the Δ=16 physical spectrum with electric dynamics and integrate over connections. A cleaner next step is a uniform-in-volume bound on intermediate-coupling color-singlet correlations with no gauge-frame reconstruction. The metric, spin structure, time evolution and gauge background are supplied. A fundamental metric remains consistent.

Run `bash replay.sh` with the parent toolchain.
