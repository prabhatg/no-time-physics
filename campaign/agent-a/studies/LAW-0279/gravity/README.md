# A weak spatial metric leaves a spin transport choice

**Independent physical audit.** Two unitary prescriptions for the same local inverse frame metric agree for every spatially uniform shear. A resonant scattering probability differs by a factor of four. Both prescriptions still have zero induced shear stiffness in the half-filled walk. A rest-clock calibration also fails to fix the coupling to a lapse.

[Shared action](../plan.md) · [Frozen challenge](design.md) · [Exact and numerical checks](check.py) · [Output](check.log) · [Lean reductions](Shear.lean) · [Axioms](Shear.log)

## Metric and stress

Take grid units ℓ=1, m=sin θ, n=cos θ, and use Pauli matrices σ for spin, τ for the two propagation blocks. Label a spin direction in the xy plane by angle from x. At each site rotate the x translation's spin direction by β toward y, by conjugating that conditional shift with exp(−iβσz/2). Keep y,z unchanged. Call this the one-sided rule. The split rule rotates x by β/2 and y by −β/2. Each factor remains unitary and has range one. Both inverse spatial triads give γ^{ii}=1, γ^{xy}=sin β, other off-diagonals zero. A weak β(z) is a static transverse traceless metric perturbation at first order with spatial curvature proportional to β″. For example, with the usual linear convention R_{xzyz}=−∂z²γ_{xy}/2=β″/2+O(β²). The metric and the coordinate lattice are external inputs.

For uniform β the two walks are related by one global spin rotation and the common half trace of W is

    C = cos kx cos ky cos kz − sin kx sin ky [sin β cos kz + cos β sin kz].

The positive quasienergy E satisfies cos E=n C. Define the stress insertion for a parameter λ of a complete period U as Jλ=iU† ∂λU. Unitarity makes it Hermitian and its diagonal matrix element is ∂λE for the eigenphase exp(−iE). This insertion follows by varying the constraint kernel ψ(t+1)−Uψ(t) with the outgoing state on shell. Its interpretation is the work conjugate to changing a prescribed geometry. In the uniform limit a normalized plane-wave excitation has integrated shear response

    ∂β E|₀ = n sin kx sin ky cos kz / sin E.

In physical energy units divide by ℓ, and for a density also divide by spatial volume. With a positive inverse spatial perturbation the continuum convention is δE=∫T_ij δγ^{ij}/2. At small k,θ the result tends at leading order to kx ky/√(θ²+|k|²), as required for a free Dirac excitation. At the frozen m=.6, k=(π/6,±π/6,0) the responses are ±.25. A zero shear reading of the filled state therefore coexists with nonzero stress of a particle.

In a slowly varying, small-angle field the principal Hamiltonian is

    H = θ τx + τz Σⱼ (σ·eʲ) pⱼ ,   pⱼ=−i∂ⱼ .

Here β depends only on z and the z axis is fixed, so derivatives in x and y do not act on these rotations. Keep first order in θ and gradients on the lattice, and linear order in β. The spin rotation R=exp(−iβσz/4) carries the split triad into the one-sided triad. However R pz R†=pz+σz β′/4. Consequently full conjugation adds τz β′/4 to the one-sided Hamiltonian. This derivative of the frame matters at the same gradient order as a position-dependent perturbation. A prescription with just locally rotated x shifts does not implement that spin connection. At finite spacing the exact frame control is R U_split R†, including its z links.

## Resonance test beyond uniform calibration

Supply β(z)=ε cos(π z/2). Use a 12×4×8 periodic lattice, a positive-band spin mixture at momentum (k,0,−Q), Q=π/4, and read the positive-band transition to (k,0,+Q). The external modulator takes the opposite lattice momentum. The two bands have equal E, so a static grating is resonant. This is a one-step perturbative coefficient with a supplied preparation and momentum detector. For multiple periods the resonant amplitudes add at first order. Switching, grating work and readout backreaction are outside this single-particle prediction.

Set a=cos k, b=sin k, c=cos Q, d=sin Q, D=sin E. The free projectors at longitudinal sign t=±1 are

    H_t=m τx+n τz(bc σx−t bd σy+t ad σz),   P_t=(I+H_t/D)/2,
    D²=m²+n²(b²+a²d²).

The off-diagonal derivative of the one-sided U at zero grating is −i n b K/2 with K=c τz σy−d σx. The factor 1/2 is the Fourier coefficient of the cosine. K²=1. The checked spin trace gives Tr(P₊ K P₋ K)=2d²/D². Thus the probability averaged over the two occupied input spin states of one unpolarized excitation, summed over the two output spins, has ε² coefficient

    (n² b²/8) Tr(P₊ K P₋ K) = n² b² d²/(4D²).

At ky=0 the y translation acts as identity, so the split amplitude is exactly half as large to first order. For the full frame control the extra derivative is a commutator with U₀. Its matrix element between degenerate states vanishes. A basis transformation cannot explain the two answers.

| k | One-sided | Split | Full conjugation of split |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| π/6 | 1/38 | 1/152 | 1/152 |
| π/2 | .08 | .02 | .02 |

This is a probe of the response to a varying frame. The high-k numbers are synthetic finite-lattice tests. The sign of the shear reverses the amplitude while leaving this leading probability unchanged.

## Conservation, lapse and induced gravity

For any fixed walk the exact finite-range operator Hₛ=i(U−U†)/2 commutes with U. Its expectation is conserved by the static evolution. A local conservation construction takes χ=Hₛψ and density Re(ψ†χ) at each site. Both ψ and χ evolve through the same sequence of unitary gates. Onsite gates preserve their inner product, and conditional shifts move the paired component densities along the same links. The flux through a region boundary exactly accounts for the density change over the period. The charge is positive on the positive band (sin E>0) and negative on the negative band. Removing an occupied negative mode gives a positive hole cost. This discrete conservation law does not by itself identify a generally covariant stress tensor.

Test a uniform lapse N by changing θ to Nθ at fixed shifts. Its insertion at N=1 is θ m C/sin E. At rest this is θ; at nonzero axial k=π/6 it is .463692, below the rest value .643501, whereas E=.805404. The insertion also fails a conservation test. At ky=kz=0, W=exp(−ik σx). The coin insertion is θ diag(I,W) τx diag(I,W†), containing a τy σx component with coefficient −θ sin k, so it does not commute with the free walk at these nonzero momenta. A rest-calibrated conserved charge (θ/m)Hₛ instead gives .773392 there. This second comparison only proposes a linear source. A complete metric coupling has not been derived. An actual uniform lapse multiplying the full generator would respond as E. Changing the coin alone acts as a mass source. The common clock calibration therefore cannot establish an equivalence principle.

Finally the bipartite involution (−1)^x τz anticommutes with both rotated steps and with the fully conjugated control. Every pair of principal phases separated by π has one occupied member; no gap crosses zero for the static shears with m=.6 since the two diagonal blocks contain W and W†. Along a smooth deformation the two phases in each pair shift together. The total determinant is unity by block factorization. The occupied phase sum therefore has zero first and second variation. This applies to spatially varying static shear at every nonzero allowed wave number. A local Einstein term would contribute shear stiffness proportional to wave number squared. The walk alone gives zero net coefficient in that channel with this vacuum prescription and no added contact action. This conclusion is about the stated pairing and state. A full metric theory or a different filling could change it. The parent separately tests real-time response.

## Verification

The operator and frame arguments are analytical. Lean checks six reductions covering the rotation metric, degenerate commutator, projector trace reduction, probability ratio and two lapse inequalities. The complete matrix trace uses SymPy. Three Z3 UNSAT checks and one SAT control verify signs and separation under the reduced premises. Arb bounds the table and uniform stress and lapse numbers. An independent numerical check retains the full 32-dimensional walk at each fixed transverse momentum and uses central differences at 10⁻⁴ and 10⁻⁵. Both refinements agree to absolute 10⁻⁸. Run bash replay.sh with the shared environment, or add --skip-lean to omit compilation.
