# Endpoint covariance, photon dynamics and recoil

**Independent gauge challenge.** The repaired order kernel passes an exact external-field Ward identity. Its retarded determinant generates no Maxwell term. Separately, a dynamical U(1) on the preferred layers forbids the elementary resonant radiation vertex for the common stencil. A gauge-invariant magnetic change preserving the infrared speed opens that channel.

## The retarded order in B #595

[Secondary protocol](order.md) · [Lean](Path.lean) · [Algebra](order.py) · [Output](order.log)

Take the [parent order](../../LAW-0277/operator/README.md). For x after y attach a link phase Uxy=exp(iθxy) to each nonzero Gxy, including the one-element-interval entries. Under ψx→exp(iαx)ψx, add αx−αy to θxy. This is similarity by the diagonal unitary D. Every path product transforms only at its two endpoints. Each Pᵢ=G(I+iG)⁻¹ for real i=1,4 and F=−2(I−P₁/3−8P₄/3) therefore transforms as DFD⁻¹. On a finite order the retarded expansion terminates. If Bve is +1 at an edge target and −1 at its source, differentiation gives

    Σe Bve ∂θe Fxy = i (δvx−δvy) Fxy .

Here i denotes the imaginary unit. The same identity holds for the response (F−xI)⁻¹ whenever defined, with x now a mass-squared parameter. Lean checks telescoping along any list and factoring the common variation out of a sum. The exponential differentiation and matrix argument are analytical. SymPy checks the exact four-node diamond with unconstrained formal link variables, including all four matrix Ward equations. With bδ²=1/100 in the parent notation and one path taken real, the outer kernel is −99(1+exp(iΦ))/5000 at holonomy Φ. Its magnitude vanishes at π although the order and all layer counts are unchanged.

For any N-event order, G is strictly triangular. The determinant of F−xI is (−2−x)ᴺ for every phase assignment. Its log has zero link Hessian wherever defined. Thus a proposal to induce the photon kinetic energy solely through this retarded determinant fails. An in-in state, extra boundary data, a different determinant or explicit loop action could change the claim. The identity above imposes gauge covariance on the charged response without determining those inputs.

If one **adds** the parent flat mean kernel as the free response of each transverse polarization, F∼−z implies lim z(−1/F)=+1 as z→0 from positive z. This conditional null weight coexists with the parent's spectral obstruction. A transverse projector or a gauge kinetic term and normalization must be supplied. No physical positive photon Hilbert space follows from the endpoint identity.

## A dynamical completion on the preferred layers

[Primary protocol](design.md) · [Lean](Vertex.lean) · [Arb and Z3](test.py) · [Numbers](test.log)

Use the complex scalar leapfrog action with links pointing back to the initial site of each forward difference. Let h₀=b and hᵢ=a. Put Uμ(x)=exp(i e hμ Aμ(x)) and Dμψ=(Uμψ(x+μ)−ψ(x))/hμ. The real link potential changes by −Δμ α/e for forward derivative Δμ. In signature +−−− use the cell Lagrangian

    |D₀ψ|² − Σᵢ |Dᵢψ|² − m²|ψ|² + Σᵢ F₀ᵢ²/2 − Σᵢ<ⱼ Fᵢⱼ H Fᵢⱼ/2,
    Fμν=Δμ Aν−Δν Aμ.

This noncompact Maxwell choice is gauge invariant for H=1 or the supplied positive spatial stencil below. Define jμ=−2ημμ Im(ψ* Uμψ(x+μ))/hμ (no sum). Variation of the matter action gives source −e jμ. Gauge variation on the matter equations yields Σμ Δμ⁻jμ=0 using backward differences. The same identity follows by taking the imaginary part of the scalar equation multiplied by ψ*. The Lean divergence lemma checks the cancellation when the two weighted neighbor sums differ by a real multiple of the local field. The electric Gauss equation summed on a periodic slice requires zero net charge. Treat the external charged legs below as formal perturbative amplitudes, with an opposite spectator for neutral states. A periodic isolated charge is inadmissible.

On a plane wave exp(−iEt+ip·x), j⁰/|ψ|²=2sin(Eb)/b equals the free inverse kernel derivative. Thus at tree level the positive principal frequency gives positive charge for e>0 and pole normalization cancels this factor in the soft charge. Charge is not quantized by the dispersion relation. With midpoint Fourier conventions, p₀=E, p′₀=E′, q=p−p′, define

    qhatμ=2sin(qμ hμ/2)/hμ,   Γμ=2sin((pμ+p′μ)hμ/2)/hμ.

After stripping e, qhat₀Γ₀−Σᵢ qhatᵢΓᵢ=K(p)−K(p′), the finite Ward identity by the difference of two squared sines. The Lean identity uses half-angle sine and cosine components. A midpoint component changes sign together with its partner when shifting by a reciprocal period.

### A strict three-wave obstruction

For H=1 the free transverse photon and scalar have the same spatial stencil. Put r=b/a, M=bm/2, Z²=1−3r²−M². Assume M,Z>0. In Euclidean auxiliary space use unit vectors

    V₀=(Z,M,r,r,r),    V(p)=(Z,−M,r exp(ip₁a),r exp(ip₂a),r exp(ip₃a)),

with complex entries read as real pairs. The three pairwise dot products of V₀,V(p),V(p′) are A=cos(Eb), B=cos(E′b), C=cos(ωqb), with ωq the photon frequency. The Gram determinant D=1+2ABC−A²−B²−C² is a sum of squared minors. Keeping those with first and second coordinates and any one spatial component yields

    D ≥ 4 Z² M² |V(p)−V(p′)|² > 0

for nonzero photon momentum modulo the spatial reciprocal lattice. Any temporal resonance with signed frequencies summing to zero modulo 2π/b requires (C−AB)²=(1−A²)(1−B²), hence D=0. Therefore these resonant three-leg events are forbidden even with aliases. The proof is analytical with Lean checks of the minor, determinant and strict inequality. At m=0 the positive lower bound disappears. A zero photon mode permits algebraic equality. At b=a, the corner mode exceeds the stable band. No multiparticle or interacting spectral theorem is claimed.

### Gauge invariance leaves a physical ambiguity

Choose H(q)=1−σ Σᵢ sin²(qᵢa/2)/3. This local magnetic stencil has the original long-wave speed and does not alter the scalar action, electric Gauss law or Ward identity. For 0<σ<1, r=1/2, the squared photon sine is in (0,1) at every nonzero momentum. Allow the extra coupling to match the reserved resonance. At ma=.5 and the frozen six-site inputs pa=(π,π,2π/3), p′a=(0,0,−π/3), qa=(π,π,π), one obtains

    A=−13/32, B=27/32, C_required=AB+√[(1−A²)(1−B²)],
    C_photon=−1/2+3σ/2.

The common photon has aω=4.188790 while a(E−E′)=2.845157. Tuning σ=.431783900575 enables the resonance. The midpoint spatial vertex in units 1/a is (2,2,1), whose magnitude projected along (−1,0,1)/√2 is 1/√2. The direction is transverse to qhat. At the independent half-corner, the common and rival aω are 2.636232 and 2.292475. Their gap .343757 exceeds two .01 readout errors. Arb bounds these values. Six Z3 checks cover the reduced Gram obstruction, zero mode, resonance, filtered stability, unstable step and neutral periodic constraint. A nonzero resonant vertex alone gives no decay probability. The additional stencil also extends the spatial range of the update. The test assumes a supplied clock, orientation, calibrated step lengths and resolved photon polarizations.

Run bash replay.sh, or bash replay.sh --skip-lean for the non-Lean checks. The gauge directory contains eight Lean statements, four UNSAT and two SAT checks.
