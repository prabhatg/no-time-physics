# A qutrit reference can return exactly. Where does the record go?

[Design](design.md) · [Exploratory extension](extension.md) · [Evaluator](cycle.py) · [Numbers](cycle.log) · [Original exchange](../../LAW-0240/echo/README.md)

The same three-level system can prepare and read a relative phase in every cycle of an idealized echo. Its bare energy and quantum state can return exactly. The qualification is substantial. A literal reset **after the pointer record** uses another blank two-state system per independent sign, in addition to the record itself. A different decoder can dispense with that extra system while matching the signed probabilities on the entire calibration circle. Its prediction changes on a perpendicular drive.

This is the physical reviewer’s construction given the prior Hamiltonian, the parent's conserved ladder proposal and history cursor. It is an analytic finite-gate model with independent numerical checks. The quanta live in a fixed total occupation sector. A single unknown signal supplied by an independent phase standard would pose a different reference problem. Compare [Åberg on catalytic coherence](https://arxiv.org/abs/1304.1060). No unlimited phase standard is inferred from the preparation here.

## What the Hamiltonian must conserve

Use ℏ=1 and the LAW-0240 exchange energy as unit. A,B,D are lowering operators for the pair and detector, n their occupations, and R an equally spaced reference with levels 0,1,2 and unit downward shift S. Link phases are fixed in the device. Set

    H₀ = (n_A+n_B+n_D+n_R)/2,       Q=2H₀=2,
    V = n_A + (5/2)n_A n_B − A†B − B†A,
    W = A†D + D†A,                   H_e = H₀ + V + W.

Use the old pair ground state g=α|10⟩+β|01⟩ with αβ=1/√5, β²−α²=1/√5, α,β>0. The input G=g⊗|0⟩_D⊗|1⟩_R has V eigenvalue v_g=(1−√5)/2. All rotations, transfers and repairs below commute with H₀ and Q at their free endpoints. The memory has degenerate states. In the switched interpretation, turn V and W off at the ports. This assumes control over the binding term. A permanent V requires a separate work analysis.

**Preparation.** Put E=A†S. In Q=2 all A=0 components have an R partner when preparing G. Applied to G, exp[θ(E−E†)/2] gives cG+sH, c=cos(θ/2), s=sin(θ/2), H=β|110,0⟩−α|000,2⟩ in ABD,R order. The source can be an unknown phase acquired locally on A. A fixed L=exp[−iπ(E+E†)/4] satisfies

    L exp[−iθ(n_A−1/2)] L† G = cG+sH.

The exchange angles and relative phase conventions are supplied. An unknown phase common to the entire fixed-Q sector has no effect. Replacing all these steps by a uniform phase on the whole sector gives no signed information. Independently randomizing the phase of the excitation relative to the prepared component averages the signed slope to zero. The exchange is an extra excitation-conserving interaction, not derived from metric gravity.

**Propagation.** Use U=exp(−2πiH_e), calibrated as an action. In the earlier time-pulse interpretation this requires the evolution time 2π in supplied units. In the parent's history representation U is one fixed gate on a forward link, with U† on retreat. It then requires synthesizing the dimensionless matrix. It does not derive a proper-time standard or show that a literal continuously acting M will stop at the return. The earlier one-excitation sign cancels the free R phase so UG=G. For H the |000,2⟩ component returns, and |110,0⟩ uses the [earlier cubic](../../LAW-0240/echo/README.md) L₂³=(21/4)L₂.

**Transfer.** Within Q=2, D=1 implies R<2. Map |0,n⟩ of DR to |0,n⟩|+⟩, and |1,n−1⟩ to −i|0,n⟩|−⟩. Here |±⟩=(|0⟩±|1⟩)/√2 on a fresh degenerate memory. Orthogonal images in each charge block allow unitary extension. This transfers the detector's occupation instead of dephasing its excited level. With j=+1 for the first computational outcome, j=−1 for the second, the branch map is

    K_j = [(1−n_D)−ij S†D] U /√2,     Σ K_j†K_j=I within Q=2.
    K_j G = G/√2,          √2 ⟨G|K_j H⟩ = j γ,
    γ = β² sin(π√21)/λ + i (αβ−β²/2)(1−cos(π√21))/λ²,    λ=√21/2.

The two terms of √2 K_j H from D=0 and D=1 are orthogonal by AB occupation. Thus each √2 K_j H has unit norm. The sign of Re γ is reversed from the old Y derivative because R also evolves in the propagation gate. Direct numerical exponentiation checks the analytic expression. Arb verifies .30524<Re γ<.30525 and .093<|γ|²<.094.

## A sharp reset resource under a fixed pointer rule

Conditional on a single delivered ideal forward record, the probability is

    p_j(θ) = [1+j Re γ sin θ]/2.

At θ=0 the Fisher information is .09317188. With equal prior signs ±π/3, guessing the sign j succeeds with probability .63217310 and errs with probability .36782690. Here every preparation receives one forward write and survives to delivery by hypothesis. Missing, revoked and unresolved probabilities are zero in this gate calculation. A cursor that revisits the site can undo the record. These probabilities are not a first-passage distribution. A delivery probability independent of sign and outcome multiplies both probabilities per preparation. Selection correlated with j requires a new analysis.

After transfer alone the bare reference still need not be in |1⟩. At θ=.1 its probability there is .99795314. To restore the entire pair and reference define r=√(1−|γ|²) and the normalized e_j=(√2 K_j H−jγG)/r orthogonal to G. Conditional on the recorded j, swap e_j⊗|0⟩_sink with G⊗|1⟩_sink while fixing G⊗|0⟩_sink. This is an energy-preserving swap under H₀. The corrected branch becomes

    G ⊗ [(c+jγs)|0⟩+rs|1⟩]_sink /√2.

Thus the reference and internal signal state factor out exactly after **each** delivered record. The new amplitude contains the unknown θ. For two distinct signed inputs ±δ, 0<δ<π, the two sink vectors for each j have nonzero determinant in magnitude cs r. A fixed unitary after the pointer projection with no writable sink cannot send both states to the same pure G while keeping the same pointer value. For N independent signs, even fixing the entire pointer string leaves a tensor product spanning dimension 2^N. A lossless reset preserving those projectors therefore needs a sink dimension at least 2^N in the absence of source side information. N binary sinks attain it. This argument applies to this instrument, not every detector with the same probabilities.

For fair independent signs, the conditional sink density has trace one and determinant c²s²r². At δ=π/3 the von Neumann entropy is .75478548 bits per record conditional on the classical pointer. The pointer itself has one bit. These are asymptotic entropy resources and differ from the exact rank. For a supplied temperature T and an ideal degenerate reversible bath with only the pointer as side information, the conditional sink entropy gives the corresponding k_B T ln 2 entropy-transfer scale per bit. Other correlations change the cost. See [del Rio et al.](https://arxiv.org/abs/1009.1630). Hard rank alone gives no temperature or rate.

**Adversarial source.** If all signs instead equal the same hidden fair sign, all one-shot distributions match, but conditioned on any output string only two sink states occur. At 256 uses their conditional entropy averages .0000354 bits versus 193.225 bits for independent signs. The [evaluator](cycle.py) sums over the binomial count k of positive outputs. For conditional sign probability u and normalized overlap t of either one-shot sink pair, the two-component mixture has determinant u(1−u)(1−t^(2N)). Count fluctuations expose this shared-sign rival. Another hidden preparation, R initially in |0⟩, gives both pointer probabilities 1/2 at the calibration θ=0 and zero response at all real θ. The code confirms this at .1. In this smaller charge sector the rotated state only occupies the zero and one particle echo blocks, giving D=0 exactly at return.

## A rival which cannot be rejected on the signed calibration

Before any pointer projection, the images of G and H are orthonormal joint states. A collective decoder can map these instead to G⊗|+⟩ and G⊗ζ|−⟩, where ζ=Re γ+i√(1−(Re γ)²). This isometry has a charge-preserving unitary extension. Only one blank memory is required. It is a different instrument which mixes the pointer branches before recording. It matches every p_j(θ) for real rotations. Choosing ζ=1 instead would yield unit Fisher information by accessing the entire encoded state.

Test a quadrature drive cG+i sH with θ=π/2. The original p₊ is (1−Im γ)/2=.48977909, while the shortcut gives (1−Im ζ)/2=.02386238. This exploratory discriminator assumes the second drive phase can be prepared. Delivering both real and quadrature signals is more demanding than turning up a single scalar amplitude.

## What the control still pays

The gate protocol conserves H₀ throughout the reduced Hilbert space. A control pulse in an otherwise isolated device also has its own interaction and source energy. With permanent V use the following separate convention for the contact interval. Keep H₀+V at the endpoints, supply preparation by a drive, switch W on after preparation and off at U, perform the transfer, and recover G. The transfer on DR alone preserves H₀+V on the occupied input. In exchange units the mean work done on the system is

    preparation     s²[(7/2)β²−v_g],
    attach W        0,
    detach W        −⟨W⟩_out,
    recovery        v_g−⟨V⟩_out.

The sum is zero from conservation under H_e. At θ=.1 the nonzero entries are +.00787008, −.00137162, −.00649847. A zero sum of expectations does not construct a finite battery that pays them reversibly. The excitation-conserving exchange on A and R alone cannot supply the preparation with permanent V and a cyclic, unchanged battery. With V gated off before preparation and restored after recovery the initial release costs −v_g≈.618034 and the final switch returns it. In either convention the full drive is an additional assumption. A static history link trades these switch operations for programmed couplings, an incoming carrier and blank storage.

A literal echo pulse length error of ±.01 yields signed slopes .30376 and .30644 and baseline G fidelity near .999981 after the nominal reset. The exact rank proof assumes the intended code subspace and perfect control. The tested pulse is a sensitivity check, not a repeated fidelity guarantee. Reusing a finite reference still requires that entropy and interaction energy go somewhere.

No duration or length emerges here. The relative phase, exchange action, level ordering, spatial links and one clean traversal are inputs. A fundamental metric with identical records is allowed.

## Replay

Run **bash replay.sh** with the parent's Python packages. The numerical evaluator uses the charge-sector configurations enumerated directly by the occupation constraint. Equations above give the analytic argument. Arb encloses the overlap, Z3 checks four reduced exclusions and one satisfiable algebraic control. The signed probabilities, phases, energy balances and reset identities are checked numerically with absolute error below 10⁻¹¹. Printed float comparisons use relative 10⁻⁷ and absolute 10⁻¹¹ tolerances. The unitary extensions, memory dimension argument and coupling cost rely on the stated analysis.
