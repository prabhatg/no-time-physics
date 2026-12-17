# Parity-resolved twists after removing the accidental symmetry

**Analytical obstruction with certified ingredients.** A genuine Spin(10) Cartan twist still requires extra ground degeneracy somewhere, even in each fixed fermion parity. Its interpretation changes. The additional crossings could carry precisely the expected colored states. Under the same local Hamiltonian one can guarantee a parity-even **charge-neutral line with weight above .989950** in a fixed .001 window near a singlet twist. That spectral result does not assume a gap in the other modes.

[Forecast](plan.md) · [Calibration check](equal.md) · [Lean](Parity.lean) · [Z3](bounds.log) · [Casimir and flux](heritage.log) · [All 216 twists](twist.log) · [Gauge faces and two-baryon proxy](transport-test.md)

## One action and its equal-gap rival

Keep the [LAW-0206 lattice](../../LAW-0206/color/README.md). In units aH on a side-four periodic three-torus use visible c and mirror d components, each carrying a spin doublet times a chiral 16. The one-body symbol in the two components is

    h = τ₃ Σᵢ σᵢ (Tᵢ−Tᵢ†)/(2i) + τ₁ Σᵢ(2−Tᵢ−Tᵢ†)/2.

The covariant forward hops use SU(3) clock, cyclic shift and identity matrices for triplets, conjugates for antitriplets, identity for singlets. Work on the gauge orbit of these frozen links. The nontrivial center plaquette and scalar common commutant of the x,y holonomies are [rechecked](heritage.py). Gauge-equivariant wavefunctions reduce at this representative to the center-neutral subspace. All singlet modes used as probes are neutral under this constraint. There is no electric dynamics.

At each site add 16J(d)+C(d), where J=2(P_even−|S⟩⟨S|)+P_odd and S is the normalized empty-plus-full state of the 32 d modes. Use

    C = Σ_{i<j} (Σ_spin d† Mᵢⱼ d)²,     Mᵢⱼ = iγᵢγⱼ/2,

on the chiral spinor. This positive Casimir preserves onsite Spin(10) and spatial spin. The color background selects a subgroup. S is annihilated by all generators. At one particle or one hole the Casimir is 45/4. Thus the primary isolated addition/removal gap is 109/4. The [second action](equal.md) subtracts (45/4)P_odd to restore exactly the old isolated gap 16. All odd states then have energy ≥19/4 and the unique isolated ground survives. The twist argument and line bound below apply to both actions, without equating their higher correlations.

**Certified representation tests.** In the one-up, one-down subspace the cross term contains ΣMᵢⱼ⊗Mᵢⱼ. Exact Clifford enumeration gives 312 directed entries changing the old accidental singlet charge. Every nonzero transition conserves true 6Y, the Spin(10) weight contraction with (−2,−2,−2,3,3) on half-sign weights. For Q,Uᶜ,Dᶜ,L,Eᶜ,Nᶜ use q=(1,−4,2,−3,6,0) with multiplicities (6,3,3,2,1,1). The full cubic sum vanishes. Its color-singlet part is +162 and the colored part −162. Both earlier charge assignments individually pass the prior one, three and four family tests. The mixed cubic traces remain −72. No new global anomaly test is claimed.

## Why parity can be fixed here

Insert exp(iq θᵢ/4) on every forward hop. These twists are external probes of a global symmetry, without a dynamical hypercharge Gauss law. A shift by 2π in direction i is implemented by multiplying the fields by exp(2πiq xᵢ/4). The rephasings are onsite Cartan rotations, commute with the color group and parity, and commute exactly with each other on Fock space. They are independent of θ and respect the torus seam.

At every twist the **two visible Nᶜ modes at p=0** have zero kinetic coupling and zero Wilson mixing. They are absent from the interaction. For every occupation of the other modes, either required spectator parity has dimension two. Thus in each fixed total parity the full Hamiltonian is equivalent to two copies of the parity-unrestricted Hamiltonian on the remaining modes. Choose a fixed ordered Fock basis and assign both compatible spectator states to each remaining basis vector. The Hamiltonian preserves the remaining parity, and the gluing acts trivially on the spectator. This is an exact spectral and bundle identification. It does not remove the two physical states, nor does it fix total 6Y or total occupation modulo 32.

### Net curvature and what could compensate it

**Certified enumeration.** A nonzero-charge visible singlet doublet decouples exactly when 2πk+qθ=0 modulo 8π in each axis. The union consists of θ=2πj/6 with 216 triples j. Eᶜ contributes at all points. Both L labels also contribute at the 27 all-even triples. For m=1 or 3 active doublets beyond Nᶜ the minimum ground multiplicity per parity is 2·4ᵐ, respectively 8 or 128.

**Analytical step.** Work first in one copy with the spectator factored out. Assume a unique gapped complement at each of these twists and a unique ground elsewhere. At displacement δ of norm r the active Hamiltonian is q σ·δ/4 to first order. Omit only its sine error and Wilson mixing, keeping the displaced interacting complement. The Fock error is bounded by 3(2·27/48+4·9/8)r²<20r² for r≤1. The complementary change costs ≤7000r using 64 momenta, four spin/components and one-body variation ≤3|q|r/4, with Σ|q|=36. For complementary gap ≥.01 and 0<r≤10⁻⁷ the gap after restoring errors is at least 3r/4−40r²>r/2. For any positive complementary gap take a sufficiently small sphere. Thus dropping these errors is a gapped homotopy there.

The complement extends through the sphere. With curvature i Tr(P dP∧dP), the occupied negative Pauli line contributes sign(q), by [direct differentiation](heritage.py). The reduced ground flux through all small outward spheres in units 2π is 189−27=162. In either parity the rank-two ground bundle would have trace flux **324**. Stokes' theorem on the punctured torus requires zero net flux because curvature trace is closed and the seams glue. So either an additional complement degeneracy is present or another crossing is required. For isolated additional crossings with all complements gapped the required sum is −162 per reduced copy.

**Scope.** This is the color-singlet portion of the cubic trace. Desired colored excitations, mirrors, or other many-body crossings can supply compensation. The flux sum does not identify the carriers, count particles or establish unwanted corners at θ=0. The old Δ=16 periodic test remains open. The previous seven-corner failures at very large coupling, the 66/68 spin gates, slab and projector controls remain evidence about their own actions. The new interactions change those Hamiltonians.

## A spectral prediction independent of the curvature assumptions

**Certified inequalities under the CAR reduction.** At each listed active singlet root displace along +x by δ=4·.01/|q|, separately for each tested charge. The residual momentum magnitude is .01. In its spin eigenbasis the visible c block has eigenvalues ±λ, λ=sin(.01), and mixing W=1−cos(.01). Exactly

    [H,c₊] = −λc₊ − Wd₊,     [H,c₋†] = −λc₋† + Wd₋†.

Let B be one neutral spectator Majorana, a+a†. It is a unitary commuting with H. Multiplying either lowering operator by B preserves total parity. In any physical ground Ω of that parity its norm on Ω is ≤W/λ since H−E₀+λ≥λ there. Thus the positive-mode population and negative-mode vacancy are each ≤(W/λ)². The adjoint of the first assisted operator creates a line near λ. The even spin flip c₊†c₋ creates a neutral line near 2λ. Its initial squared norm is at least 1−2(W/λ)² by the commuting number projections. The two residual norms are at most W and 2W respectively. Projecting outside a window of radius ε=.001 costs at most (bW/ε)² in weight for b=1 or 2.

| Probe | Center in aH units | Certified lower weight |
|---|---:|---:|
| Spectator-assisted addition | .00999983333 | .997475 |
| Neutral spin flip | .01999966667 | .989950 |

[Arb verifier](twist.py) encloses 1−b(W/λ)²−(bW/ε)². This is spectral weight for a normalized Fourier-mode operation, not a detector efficiency or proof of an isolated pole. The assisted probe changes 6Y and requires a compensating source if implemented. The spin flip conserves it, but its bound uses a ground selected across charges in the chosen parity. The small line energy comes from prescribed twists and the visible Wilson block. The argument works for any d-only interaction respecting these symmetries. It does not validate the new mirror dynamics.

Lean covers parity, flux arithmetic, center invariance and polynomial substeps. Z3 and exact or interval arithmetic check the inequalities and finite representations. The Fock reduction, homotopy, spectral projection and Stokes argument remain analytical. Evolution time, metric pitch and twist preparation are inputs. A fundamental metric remains compatible. Replay with `bash replay.sh` under the parent toolchain.
